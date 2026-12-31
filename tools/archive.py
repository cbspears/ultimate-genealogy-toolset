"""Local archive operations. No remote clients, shell invocation or background jobs."""

from __future__ import annotations
import csv
import datetime
import hashlib
import os
from pathlib import Path, PureWindowsPath
import re
import stat

KIT = Path(__file__).resolve().parent.parent
HEADERS = {
    "people": "person_id,display_name,other_names,sharing,notes",
    "relationships": "relationship_id,from_id,role,to_id,source_id,locator,confidence,sharing,reason",
    "sources": "source_id,title_or_teller,kind,repository,collection,date_of_item,page_or_time,url,date_accessed,local_file,sharing,notes",
    "claims": "claim_id,person_id,claim,event_date,place,source_id,page_or_time,exact_words,confidence,sharing,reason",
    "stories": "person_id,title,claim_ids,sharing,sha256",
}
MANIFEST = "path,bytes,sha256,captured_utc"
GRADES = ("Confirmed", "Probable", "Family story / Unverified")
ROLES = {
    "biological_parent": ("biological parent of", "biological child of"),
    "adoptive_parent": ("adoptive parent of", "adopted by"),
    "parent_unspecified": (
        "parent of",
        "child of",
    ),
    "step_parent": ("stepparent of", "stepchild of"),
    "foster_parent": ("foster parent of", "foster child of"),
    "guardian": ("guardian of", "in the care of"),
    "partner": ("partner of", "partner of"),
    "spouse": ("spouse of", "spouse of"),
    "sibling": ("sibling of", "sibling of"),
    "other": ("other connection to", "other connection to"),
}
PREFIX = {
    "people": "P",
    "claims": "C",
    "sources": "S",
    "relationships": "R",
    "stories": "P",
}


def require(truth, detail):
    if not truth:
        raise ValueError(detail)


def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def safe_code(code):
    require(
        re.fullmatch(r"[a-z][a-z0-9_-]{0,47}", code)
        and not PureWindowsPath(code).is_reserved(),
        "Use a short lowercase code starting with a letter. Digits, _ and - are allowed.",
    )
    return code


def path_ok(name):
    win = PureWindowsPath(name)
    require(
        name
        and not win.drive
        and not win.root
        and not name.startswith("/")
        and not re.search(r'[\\:*?"<>|\x00-\x1f]', name)
        and all(
            seg not in ("", ".", "..")
            and not seg.endswith((" ", "."))
            and not PureWindowsPath(seg).is_reserved()
            for seg in name.split("/")
        ),
        f"Use a portable relative name without drive, dot segments or backslashes: {name!r}",
    )
    return name


def checked(path):
    """Refuse existing symlinks, including any intermediate part."""
    p = Path(path).expanduser().absolute()
    for item in [*reversed(p.parents), p]:
        require(
            not item.is_symlink() and not getattr(item, "is_junction", lambda: False)(),
            f"Symbolic links and junctions are not supported: {item}",
        )
    return p.resolve(strict=False)


def private_target(name):
    """Keep new work outside both an unpacked kit and ordinary Git checkouts."""
    p = checked(name)
    require(not p.is_relative_to(KIT), "Choose a folder outside the toolkit.")
    for part in (p, *p.parents):
        marker = part / ".git"
        require(
            part.name.casefold() != ".git"
            and not marker.is_file()
            and not (marker / "HEAD").exists()
            and not marker.is_symlink(),
            "Choose a private folder outside any Git checkout.",
        )
    return p


def workspace(name):
    p = private_target(name)
    require(p.is_dir(), "Choose an existing project folder.")
    for key in ("people", "relationships", "sources", "claims"):
        file_in(p, key + ".csv")
    return p


def file_in(root, name):
    path_ok(name)
    p = checked(root / name)
    require(
        p.is_relative_to(root) and p.is_file(), f"Missing regular local file: {name}"
    )
    return p


def fresh(root):
    p = private_target(root)
    require(
        p.parent.is_dir() and not p.exists(),
        f"Choose a new name under an existing folder: {p}",
    )
    p.mkdir(mode=0o700)
    return p


def new_text(path, text):
    with path.open("x", encoding="utf-8", newline="") as stream:
        stream.write(text)


def write_csv(path, header, rows):
    with path.open("x", encoding="utf-8", newline="") as stream:
        w = csv.writer(stream, lineterminator="\r\n")
        w.writerow(header.split(","))
        w.writerows(rows)


def rows_of(path, header):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        data = csv.reader(stream, strict=True)
        names = header.split(",")
        require(
            next(data, None) == names,
            f"Unexpected header in {path.name}. Expected {header}",
        )
        for cells in data:
            if not cells:
                continue
            where = f"{path.name} line {data.line_num}"
            require(len(cells) == len(names), f"{where}: wrong column count")
            require(
                all("\x00" not in v for v in cells), f"{where}: invalid NUL character"
            )
            yield where, dict(zip(names, cells))


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def initialize(name, data=None):
    root = fresh(name)
    for d in ("originals", "inventory", "work", "stories", "review", "editions"):
        (root / d).mkdir(mode=0o700)
    for key, header in HEADERS.items():
        write_csv(root / (key + ".csv"), header, (data or {}).get(key, []))
    new_text(root / "NEXT.md", (KIT / "forms/NEXT.md").read_text(encoding="utf-8"))
    new_text(root / ".gitignore", "*\n")
    return root


def claim(root, code, question, scope, owner):
    base = checked(root / "work")
    require(
        all(f.strip() for f in (question, scope, owner)),
        "Supply question, scope and owner.",
    )
    base.mkdir(mode=0o700, exist_ok=True)
    job = fresh(base / safe_code(code))
    brief = (
        f"# {code}\n\nClaimed on this computer at {utc()} by {owner}.\n\n"
        f"Question\n\n{question}\n\nScope and stop condition\n\n{scope}\n\n"
        "Work only in this folder. No paid services, messages, uploads, tree edits or publication. "
        "Keep other work and originals unchanged. A claim records a reservation only.\n"
    )
    new_text(job / "BRIEF.md", brief)
    new_text(job / "RETURN.md", (KIT / "forms/return.md").read_text(encoding="utf-8"))
    new_text(
        job / "searches.csv", (KIT / "forms/searches.csv").read_text(encoding="utf-8")
    )
    return job


def crawl(folder):
    def fail(e):
        raise e

    for current, sub, files in os.walk(folder, followlinks=False, onerror=fail):
        here = Path(current)
        sub.sort()
        for part in sub:
            checked(here / part)
        for file in sorted(files):
            p = checked(here / file)
            require(stat.S_ISREG(p.stat().st_mode), f"Non-file in intake: {p}")
            yield p


def manifest_rows(root):
    inv = private_target(root / "inventory")
    if not inv.exists():
        return
    require(inv.is_dir(), "inventory must be a directory")
    for p in sorted(inv.glob("*.csv")):
        count = 0
        file_in(root, p.relative_to(root).as_posix())
        code = safe_code(p.stem)
        for where, row in rows_of(p, MANIFEST):
            name = path_ok(row["path"])
            require(
                name.startswith("originals/" + code + "/"),
                f"{where}: wrong intake directory",
            )
            require(
                row["bytes"].isascii()
                and row["bytes"].isdigit()
                and re.fullmatch(r"[0-9a-f]{64}", row["sha256"]),
                f"{where}: invalid size or SHA-256",
            )
            count += 1
            yield name, int(row["bytes"]), row["sha256"]
        require(count > 0, f"Empty capture manifest: {p.name}")


def capture(root, incoming, code):
    code = safe_code(code)
    src = checked(incoming)
    require(
        src.is_dir() and not src.is_relative_to(root) and not root.is_relative_to(src),
        "Use a separate, dedicated input directory outside your project.",
    )
    require(
        not KIT.is_relative_to(src) and not src.is_relative_to(KIT),
        "Do not ingest the starter kit.",
    )
    orig = private_target(root / "originals")
    inv = private_target(root / "inventory")
    target = orig / code
    manifest = inv / (code + ".csv")
    require(
        not checked(manifest).exists() and not checked(target).exists(),
        "Batch exists. Inspect earlier files. Do not overwrite.",
    )
    existing = {}
    for n, count, h in manifest_rows(root):
        existing.setdefault(h, n)
    source = []
    seen_names = set()
    for path in crawl(src):
        rel = path_ok(path.relative_to(src).as_posix())
        require(
            not any(part.startswith(".") for part in rel.split("/")),
            f"Hidden item detected: {rel!r}. Stage only intended files in a clean folder.",
        )
        require(
            rel.casefold() not in seen_names,
            "Filenames differ only by case. Stage separately.",
        )
        seen_names.add(rel.casefold())
        source.append((path, rel))
    require(source, "Input folder is empty.")
    orig.mkdir(mode=0o700, exist_ok=True)
    inv.mkdir(mode=0o700, exist_ok=True)
    fresh(target)
    rows, repeated = [], 0
    for path, rel in source:
        dest = target / rel
        dest.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        pre = path.stat()
        h = hashlib.sha256()
        with path.open("rb") as stream, dest.open("xb") as copy:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                h.update(chunk)
                copy.write(chunk)
            copy.flush()
            os.fsync(copy.fileno())
        after = path.stat()
        sig = h.hexdigest()
        require(
            (pre.st_size, pre.st_mtime_ns) == (after.st_size, after.st_mtime_ns)
            and pre.st_size == dest.stat().st_size
            and sig == digest(dest) == digest(path),
            f"Verification failed: {rel}. Keep both copies for review.",
        )
        name = dest.relative_to(root).as_posix()
        if sig in existing:
            print(f"Same bytes, both kept: {name} and {existing[sig]}")
            repeated += 1
        existing.setdefault(sig, name)
        rows.append([name, pre.st_size, sig, utc()])
    write_csv(manifest, MANIFEST, rows)
    print(
        f"Verified {len(rows)} files. Repeated byte sequences: {repeated}. No sources or facts added."
    )
    return manifest


def audit_files(root):
    seen = set()
    for name, count, sig in manifest_rows(root):
        require(name not in seen, f"Repeated manifest path {name}")
        seen.add(name)
        target = file_in(root, name)
        require(
            target.stat().st_size == count and digest(target) == sig,
            f"Copy changed: {name}",
        )
    folder = checked(root / "originals")
    if folder.exists():
        require(folder.is_dir(), "originals must be a directory")
        extra = [
            p.relative_to(root).as_posix()
            for p in crawl(folder)
            if p.relative_to(root).as_posix() not in seen
        ]
        if extra:
            print(
                f"Outside capture manifests: {len(extra)} files. Examples: {extra[:3]}. Check manually."
            )
    print(f"Rechecked {len(seen)} captured files against their local manifests.")
    return seen


def review(root):
    tables = {}
    warnings = []
    for key, header in HEADERS.items():
        records = tables[key] = {}
        path = checked(root / (key + ".csv"))
        if key == "stories" and not path.exists():
            continue
        for where, row in rows_of(file_in(root, key + ".csv"), header):
            ident = next(iter(row.values()))
            require(
                re.fullmatch(PREFIX[key] + r"[0-9]{4,}", ident) and int(ident[1:]) > 0,
                f"{where}: invalid ID {ident!r}",
            )
            require(ident not in records, f"{where}: duplicate {ident}")
            require(
                row["sharing"] in ("", "private", "family"),
                f"{where}: use private or family",
            )
            if key in ("claims", "relationships"):
                require(row["confidence"] in GRADES, f"{where}: invalid confidence")
            needed = {
                "people": ["display_name"],
                "sources": ["title_or_teller", "kind", "page_or_time"],
                "claims": ["claim", "page_or_time", "reason"],
                "relationships": ["locator", "reason"],
                "stories": ["title", "claim_ids", "sha256"],
            }[key]
            for field in needed:
                require(row[field].strip(), f"{where}: missing {field}")
            if key == "sources":
                if row["local_file"]:
                    p = file_in(root, row["local_file"])
                    require(
                        p.relative_to(root).parts[0] == "originals",
                        f"{where}: file must be under originals/",
                    )
                else:
                    warnings.append(
                        f"{ident}: no local original listed. Check access or oral source."
                    )
            records[ident] = row
    people, src, claims, edges, stories = [
        tables[k] for k in ("people", "sources", "claims", "relationships", "stories")
    ]

    def fam(row):
        return row["sharing"] == "family"

    by_name = {}
    for pid, p in people.items():
        name = " ".join(p["display_name"].casefold().split())
        if name in by_name:
            warnings.append(
                f"{pid} and {by_name[name]} share a display name. Review separately."
            )
        by_name[name] = pid
    for key in ("claims", "relationships"):
        for rid, row in tables[key].items():
            s = row["source_id"]
            require(s in src, f"{rid}: missing source {s}")
            ids = (
                [row["person_id"]]
                if key == "claims"
                else [row["from_id"], row["to_id"]]
            )
            for pid in ids:
                require(pid in people, f"{rid}: missing person {pid}")
            require(len(set(ids)) == len(ids), f"{rid}: self relationship")
            if fam(row) and not all(
                fam(t) for t in [src[s]] + [people[i] for i in ids]
            ):
                warnings.append(
                    f"{rid}: family marking blocked by a private source or person. Excluded."
                )
    # A cycle among confirmed parent assertions is a data error. Other readings require review.
    graph = {k: set() for k in people}
    all_parents = {k: set() for k in people}
    for rid, row in edges.items():
        who, to, role = row["from_id"], row["to_id"], row["role"]
        require(
            role in ROLES, f"{rid}: unsupported role {role!r}. Review without guessing."
        )
        if role in ("biological_parent", "adoptive_parent", "parent_unspecified"):
            all_parents[who].add(to)
            if row["confidence"] == "Confirmed":
                graph[who].add(to)

    def cycle(g):
        counts = dict.fromkeys(g, 0)
        for children in g.values():
            for child in children:
                counts[child] += 1
        ready = [k for k, v in counts.items() if v == 0]
        while ready:
            for child in g[ready.pop()]:
                counts[child] -= 1
                if not counts[child]:
                    ready.append(child)
        return [k for k, v in counts.items() if v]

    problem = cycle(graph)
    require(
        not problem,
        f"Confirmed parent cycle affecting {problem[:5]}. Review direction or competing identities.",
    )
    if cycle(all_parents):
        warnings.append(
            "Possible parent cycle involving uncertain readings. Review competing links before sharing."
        )
    for pid, row in stories.items():
        require(pid in people, f"Story {pid}: missing person")
        body = file_in(root, f"stories/{pid}.md")
        require(
            digest(body) == row["sha256"],
            f"Story {pid}: file changed. Review wording before enrolling this version.",
        )
        row["body"] = body.read_text(encoding="utf-8-sig")
        require(row["body"].strip(), f"Story {pid}: empty file")
        ids = row["claim_ids"].split()
        require(all(cid in claims for cid in ids), f"Story {pid}: missing claim")
        require(
            all(claims[cid]["person_id"] == pid for cid in ids),
            f"Story {pid}: cite this person’s claims only",
        )
        if fam(row) and (
            not fam(people[pid])
            or any(
                not fam(claims[c]) or not fam(src[claims[c]["source_id"]]) for c in ids
            )
        ):
            warnings.append(f"Story {pid}: one or more private dependencies. Excluded.")
    return tables, warnings
