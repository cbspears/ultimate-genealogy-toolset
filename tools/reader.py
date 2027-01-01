"""Render a small self-contained review file. Every field that may leave the archive is enumerated here."""

from collections import defaultdict
from html import escape
import base64
import hashlib
import re
from archive import KIT, ROLES, checked, require, new_text, private_target


def e(s):
    return escape(s, quote=True)


def approved(row):
    return row["sharing"] == "family"


def build(root, tables, filename, *, practice=None):
    require(
        re.fullmatch("[A-Za-z0-9_-]{1,65}[.]html", filename),
        "Use a new plain filename ending in .html.",
    )
    fictional = checked(root / "FICTIONAL.txt").is_file()
    output = (
        root
        if fictional and filename == "reader.html"
        else private_target(root / "editions")
    )
    output.mkdir(exist_ok=True, mode=0o700)
    dest = checked(output / filename)
    people = {k: p["display_name"] for k, p in tables["people"].items() if approved(p)}
    require(people, "No people cleared for family reading.")
    sources = {k: v for k, v in tables["sources"].items() if approved(v)}
    claims = {
        k: v
        for k, v in tables["claims"].items()
        if approved(v) and v["person_id"] in people and v["source_id"] in sources
    }
    relations = [
        v
        for v in tables["relationships"].values()
        if approved(v)
        and v["from_id"] in people
        and v["to_id"] in people
        and v["source_id"] in sources
    ]
    stories = {
        k: v
        for k, v in tables["stories"].items()
        if approved(v)
        and k in people
        and all(x in claims for x in v["claim_ids"].split())
    }
    group = defaultdict(list)
    family = defaultdict(list)
    for cid, row in claims.items():
        group[row["person_id"]].append((cid, row))
    for r in relations:
        # The relative is the subject of the label on the current person's page.
        family[r["from_id"]].append((r["to_id"], ROLES[r["role"]][1], r))
        family[r["to_id"]].append((r["from_id"], ROLES[r["role"]][0], r))

    def credit(row):
        src = sources[row["source_id"]]
        loc = row.get("page_or_time", row.get("locator"))
        return (
            f'<span class="tag">{e(row["confidence"])}</span>'
            f'<span class="cite">{e(src["title_or_teller"])} · {e(src["kind"])} · {e(loc)} · {e(row["source_id"])}</span>'
        )

    def chip(pid):
        return f'<a href="#{pid}"><span aria-hidden="true">{e(people[pid][0].upper())}</span>{e(people[pid])}</a>'

    def practice_note(row):
        if not practice:
            return ""
        # The normal reader never reads or embeds documents, exact words or reasons.
        require(fictional, "Practice passages require fictional data.")
        excerpt = row["exact_words"]
        before, phrase, after = practice[row["source_id"]].partition(excerpt)
        require(phrase, "Practice reading differs from the supplied text.")
        return (
            '<details class="reading"><summary>Read the fictional source</summary>'
            f'<p class="source">{e(before)}<mark>{e(phrase)}</mark>{e(after.rstrip())}</p>'
            f'<p class="why">{e(row["reason"])}</p></details>'
        )

    def relation(who, other, role, row):
        limit = " · type unspecified" if row["role"] == "parent_unspecified" else ""
        return (
            f'<li>{chip(other)}<span class="role">{e(role.capitalize())} {e(who)}{limit}</span>'
            f"{credit(row)}</li>"
        )

    def render(pid):
        story = stories.get(pid)
        who = people[pid]
        upper = f'<div class="kicker">Family album &nbsp; / &nbsp; {pid}</div><h1 tabindex="-1">{e(who)}</h1>'
        if story:
            paragraphs = "".join(
                "<p>" + e(s) + "</p>"
                for s in re.split(r"\n\s*\n", story["body"].strip())
                if s.strip()
            )
            links = "".join(
                f'<a class="ref" href="#{cid}">{cid}</a>'
                for cid in story["claim_ids"].split()
            )
            upper += f'<div class="narrative"><h2>{e(story["title"])}</h2>{paragraphs}<div class="refs">Check this story {links}</div></div>'
        rels = "".join(
            relation(who, other, role, row) for other, role, row in family[pid]
        )
        if not rels:
            rels = "<li>No family link is shown in this edition.</li>"
        cards = ""
        for cid, row in group[pid]:
            loc = " · ".join(e(t) for t in [row["event_date"], row["place"]] if t)
            label = f"{cid} &nbsp; / &nbsp; {loc}" if loc else cid
            cards += f'<li class="fact" tabindex="-1" id="{cid}"><div class="kicker">{label}</div><p>{e(row["claim"])}</p>{credit(row)}{practice_note(row)}</li>'
        if not cards:
            cards = "<li>No excerpts are shown in this edition.</li>"
        return (
            f'<article id="{pid}"><div class="main">{upper}<section><h2>What the records say</h2>'
            f'<ul class="facts">{cards}</ul></section></div><section class="connections"><h2>In the family</h2>'
            f'<ul class="ties">{rels}</ul></section></article>'
        )

    sortkeys = sorted(people, key=lambda k: (people[k].casefold(), k))
    menu = "".join(f"<li>{chip(k)}</li>" for k in sortkeys)
    articles = "".join(render(pid) for pid in people)
    caption = (
        "Fictional family · Practice edition"
        if fictional
        else "Private review · Keep this file in the family"
    )
    cover = (
        (KIT / "tools/fox-bend.svg").read_text(encoding="utf-8") if fictional else ""
    )
    title = "The house under the lake" if fictional else "The family album"
    assets = (KIT / "tools/album.html").read_text(encoding="utf-8")
    script = (
        assets.split("<script>")[1]
        .split("</script>")[0]
        .replace("{{first}}", next(iter(people)))
    )
    csp = base64.b64encode(hashlib.sha256(script.encode("utf-8")).digest()).decode(
        "ascii"
    )
    values = dict(
        title=title,
        notice=caption,
        cover=cover,
        menu=menu,
        articles=articles,
        first=next(iter(people)),
        script_hash=csp,
    )
    # Single substitution, so text from the archive can never become another template directive.
    html = re.sub(r"\{\{([a-z_]+)\}\}", lambda m: values[m[1]], assets)
    new_text(dest, html)
    return dest
