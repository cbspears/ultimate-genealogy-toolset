"""Compare the files on disk with the four tables. Findings are private review prompts."""

from collections import defaultdict
from archive import (
    safe_code,
    private_target,
    checked,
    crawl,
    digest,
    manifest_rows,
    write_csv,
    require,
    utc,
)


def audit(root, tables, warnings, code):
    safe_code(code)
    dest = private_target(root / "review")
    dest.mkdir(exist_ok=True, mode=0o700)
    report = checked(dest / (code + ".csv"))
    require(
        not report.exists(), "Choose a new review code. Earlier reports are retained."
    )
    rows = []
    now = utc()

    def flag(reason, key, detail):
        rows.append([now, reason, key, detail])

    for item in warnings:
        flag("table warning", "tables", item)
    claims = tables["claims"]
    edges = tables["relationships"]
    sources = tables["sources"]
    people = tables["people"]
    stories = tables["stories"]
    links = defaultdict(list)
    used = defaultdict(list)
    asserted = defaultdict(list)
    linked = defaultdict(list)
    by_person = defaultdict(list)
    for cid, r in claims.items():
        used[r["source_id"]].append(cid)
        asserted[r["person_id"]].append(cid)
    for rid, r in edges.items():
        used[r["source_id"]].append(rid)
        for f in ("from_id", "to_id"):
            linked[r[f]].append(rid)
    for pid, row in stories.items():
        for cid in row["claim_ids"].split():
            by_person[pid].append(cid)
    for sid, s in sources.items():
        f = s["local_file"]
        if f:
            links[f].append(sid)
        else:
            flag(
                "no file listed",
                sid,
                "Check for oral testimony, restricted material or a missing original.",
            )
        if not used[sid]:
            flag(
                "source not yet used",
                sid,
                "No claim or relationship references this source. Review for leads or an intentional exclusion.",
            )
    for name, ids in links.items():
        if len(ids) > 1:
            flag(
                "shared source file",
                name,
                "Check the underlying witnesses for "
                + " ".join(ids)
                + ". A book may contain many different entries.",
            )
    fingerprints = defaultdict(list)
    inventory = {}
    for name, size, sha in manifest_rows(root):
        require(name not in inventory, "Manifest contains a repeated path.")
        inventory[name] = (size, sha)
    original = checked(root / "originals")
    present = set()
    if original.exists():
        require(original.is_dir(), "originals must be a directory.")
        for f in crawl(original):
            file = f.relative_to(root).as_posix()
            present.add(file)
            sig = digest(f)
            fingerprints[sig].append(file)
            if file not in links:
                flag(
                    "original absent from sources",
                    file,
                    "Check this file against the register, including alternate copies and derivatives.",
                )
            if file not in inventory:
                flag(
                    "no capture manifest",
                    file,
                    "Check an independent receipt. Files added by hand may have no capture manifest.",
                )
            elif inventory[file] != (f.stat().st_size, sig):
                flag(
                    "bytes changed",
                    file,
                    "Hold. Compare with a verified independent copy before using.",
                )
    for name in sorted(set(inventory) - present):
        flag("missing captured file", name, "Hold. Retrieve a verified permitted copy.")
    for sig, files in fingerprints.items():
        if len(files) > 1:
            flag("duplicate bytes", sig, " | ".join(files))
    for pid, row in people.items():
        if not asserted[pid]:
            flag("no separate claims", pid, "This person may only have a name or link.")
        elif not by_person[pid]:
            flag(
                "no story entry",
                pid,
                "Claims exist. Decide whether there is enough for a story. A profile can stay brief.",
            )
        if not linked[pid]:
            flag(
                "unconnected profile",
                pid,
                "No supported tie yet. Check all sources before drawing a line.",
            )
        if row["sharing"] == "family":
            avail = [
                cid
                for cid in asserted[pid]
                if claims[cid]["sharing"] == "family"
                and sources[claims[cid]["source_id"]]["sharing"] == "family"
            ]
            if asserted[pid] and not avail:
                flag(
                    "claims held from reader",
                    pid,
                    "None of this person’s claims have both a cleared source label and a cleared claim.",
                )
    storyfolder = checked(root / "stories")
    if storyfolder.is_dir():
        for p in crawl(storyfolder):
            if p.parent != storyfolder or p.suffix != ".md" or p.stem not in stories:
                flag(
                    "story file not enrolled",
                    p.relative_to(root).as_posix(),
                    "This file stays out of the reader until reviewed and enrolled.",
                )
    # Detect literal names only, never auto-redact. Aliases, ambiguous first names and indirect references need a person.
    public = []
    for pid, a in people.items():
        if a["sharing"] == "family":
            public.append((pid, a["display_name"]))
    for sid, a in sources.items():
        if a["sharing"] == "family":
            public.append((sid, a["title_or_teller"] + " " + a["kind"]))
    for cid, a in claims.items():
        if a["sharing"] == "family":
            public.append(
                (
                    cid,
                    " ".join(
                        a[k] for k in ["claim", "event_date", "place", "page_or_time"]
                    ),
                )
            )
    for rid, a in edges.items():
        if a["sharing"] == "family":
            public.append((rid, a["locator"]))
    for pid, a in stories.items():
        if a["sharing"] == "family":
            public.append(("story " + pid, a["title"] + " " + a["body"]))
    for pid, person in people.items():
        if person["sharing"] == "family":
            continue
        needle = person["display_name"].strip().casefold()
        for key, s in public:
            if needle and needle in s.casefold():
                flag(
                    "check private name",
                    key,
                    f"Contains the literal display name of {pid}. Check context, free text and permission.",
                )

    # Private CSV for human review. Guard cells intended for spreadsheet display.
    def safe(s):
        return "'" + s if s.lstrip().startswith(("=", "+", "-", "@")) else s

    write_csv(
        report,
        "utc,review,subject,detail",
        [[safe(cell) for cell in row] for row in rows],
    )
    print(
        f"{len(present)} files, {len(sources)} source rows, {len(rows)} review prompts. No records altered."
    )
    print(
        "Read the full private report. Exact-name checks alone cannot establish that sharing is safe."
    )
    return report
