#!/usr/bin/env python3
"""Build the offline handbook from the kit's explicit list of trusted authored files.

Optional development command. Install markdown-it-py==3.0.0 in a separate
environment to regenerate after editing the guides. Never point at an archive.
"""

import argparse
import base64
import csv
import hashlib
from html import escape
import io
from pathlib import Path
import posixpath
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "Open me.html"
GUIDES = [
    "visit",
    "pages",
    "voices",
    "evidence",
    "search",
    "stories",
    "design",
    "agents",
    "prompts",
    "archive",
    "site",
]
FILES = {f"guides/{index:02d}-{name}.md": name for index, name in enumerate(GUIDES, 1)}
FILES.update(
    {
        "README.md": "about",
        "START-HERE.md": "brief",
        "PRIVACY.md": "privacy",
        "CHECKS.md": "checks",
        "AGENTS.md": "instructions",
        "examples/README.md": "story",
        "examples/case.md": "case",
        "field/README.md": "field",
        "forms/README.md": "forms",
        "forms/NEXT.md": "handoff",
        "forms/return.md": "return",
        "blank/README.md": "tables",
        "research/README.md": "directory",
        "research/how-it-ran.md": "method",
        "research/sources.md": "sources",
        "research/tools.md": "software",
        "research/github-guides.md": "github",
        "tests/agent-trials.md": "tests",
        "skills/family-history/SKILL.md": "skill",
        "tools/README.md": "commands",
    }
)
CHAPTERS = [
    "Bring one picture. Follow the answer that surprises you.",
    "Turn a phone video into a complete list of sides to read.",
    "Time, transcribe, check and share a recording in context.",
    "Separate what you saw, what you heard and what you concluded.",
    "Find the right town, the right book and a test of your best idea.",
    "Give a new reader the scene, the voice and a way to check it.",
    "Pick a tree, a map, a listening page or an entirely different view.",
    "Divide a question, compare readings and keep one set of decisions.",
    "Copy a brief for an interview, a disputed identity or an edit.",
    "Keep the originals, check your copies and rehearse a recovery.",
    "Design a family site with clear access and a private way to contribute.",
]


def read(name):
    file = ROOT / name
    if file.resolve() != file or not file.is_file():
        raise ValueError(f"Expected a regular kit file at {name}")
    return file.read_text(encoding="utf-8")


def slug(text):
    # Use the visible title of a linked heading, without the link destination.
    text = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", text)
    return re.sub(r"[^\w\s-]", "", text.lower()).strip().replace(" ", "-")


def target(filename, href):
    link = urlsplit(href)
    if link.scheme == "https":
        return href
    if link.scheme or link.netloc or link.query:
        raise ValueError(f"Unexpected link in {filename}: {href}")
    path = (
        posixpath.normpath(
            posixpath.join(posixpath.dirname(filename), unquote(link.path))
        )
        if link.path
        else filename
    )
    if link.path.endswith("/"):
        path += "/README.md"
    if path == "Open me.html":
        return "#" + (link.fragment or "home")
    if path == "README.md" and not link.fragment:
        return "#home"
    if path in FILES:
        return "#read/" + FILES[path] + ("/" + link.fragment if link.fragment else "")
    if path.startswith("../") or path.startswith("/") or not (ROOT / path).is_file():
        raise ValueError(f"Unresolved link in {filename}: {href}")
    return path + ("#" + link.fragment if link.fragment else "")


def article(filename, code, md):
    body = read(filename)
    if body.startswith("---\n"):
        body = body.split("\n---\n", 1)[1]
    tokens = md.parse(body)
    title = None
    for i, token in enumerate(tokens):
        if token.type == "heading_open":
            caption = tokens[i + 1].content
            token.attrSet("id", slug(caption))
            if token.tag == "h1":
                title = caption
        for child in token.children or []:
            if child.type == "link_open":
                raw = child.attrGet("href")
                child.attrSet("href", target(filename, raw))
                if raw.startswith("https://"):
                    child.attrSet("rel", "noopener noreferrer")
                    child.attrSet("referrerpolicy", "no-referrer")
            if child.type == "image":
                original = child.attrGet("src")
                dest = target(filename, original)
                if dest not in (
                    "assets/album.svg",
                    "assets/relationships.svg",
                    "assets/stories.svg",
                ):
                    raise ValueError(f"Unrecognized guide image: {dest}")
                child.attrSet("src", dest)
    if not title:
        raise ValueError(f"No title: {filename}")
    html = md.renderer.render(tokens, md.options, {})
    return (
        title,
        f'<template id="doc-{code}" data-file="{filename}" data-title="{escape(title)}">{html}</template>',
    )


def gallery():
    thumbs = {}
    relationships = []
    for asset in ("relationships", "stories"):
        for key, art in re.findall(
            r">(V\d\d)</text><g transform=[^>]*>(.*?)</g>", read(f"assets/{asset}.svg")
        ):
            if not re.fullmatch(
                r"(?:<(?:path|circle|rect)\s[^<>]+/>|<text\s[^<>]+>\d+</text>)+", art
            ):
                raise ValueError(f"Unexpected thumbnail markup in {key}")
            if asset == "relationships":
                relationships.append(key)
            thumbs[key] = f'<svg viewBox="0 0 294 144" aria-hidden="true">{art}</svg>'
    if len(thumbs) != 12:
        raise ValueError(f"Expected 12 sketches, got {len(thumbs)}")
    rows = list(csv.DictReader(io.StringIO(read("research/designs.csv"))))
    options = "".join(
        f"<option>{escape(group)}</option>"
        for group in dict.fromkeys(row["group"] for row in rows)
    )
    labels = {row["id"]: escape(row["view"]) for row in rows}
    diagrams = "\n".join(
        f'<a href="#{key}">{thumbs[key]}<span>{labels[key]}</span></a>'
        for key in relationships
    )
    items = []
    for row in sorted(rows, key=lambda item: item["id"] not in thumbs):
        item = {k: escape(v) for k, v in row.items()}
        picture = thumbs.get(item["id"], "")
        items.append(f"""<section class="idea" id="{item["id"]}" data-group="{item["group"]}">
          <div class="idea-top"><span>{item["id"]}</span> {item["group"]}</div>
          {picture}<h2>{item["view"]}</h2>
          <p class="question">{item["question"]}</p>
          <p>{item["interaction"]}</p>
          <p class="caution"><b>Check</b> {item["caution"]}</p>
        </section>""")
    return options, "\n".join(items), diagrams


def build():
    try:
        from markdown_it import MarkdownIt
    except ImportError:
        raise SystemExit(
            "For development, install markdown-it-py==3.0.0 separately. The supplied Open me.html is ready to read."
        )
    md = MarkdownIt("commonmark", {"html": False, "linkify": False}).enable("table")
    content = []
    chapters = []
    for path, code in FILES.items():
        title, html = article(path, code, md)
        content.append(html)
        if code in GUIDES:
            index = GUIDES.index(code)
            chapters.append(
                f'<a class="chapter" href="#read/{code}"><span class="index">{index + 1:02d}</span><span><strong>{escape(title)}</strong><small>{escape(CHAPTERS[index])}</small></span><span aria-hidden="true">→</span></a>'
            )
    groups, ideas, diagrams = gallery()
    skeleton = read("tools/guide.template.html")
    script = skeleton.split("<script>", 1)[1].split("</script>", 1)[0]
    csp = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode("ascii")
    slots = {
        "script_hash": csp,
        "chapters": "\n".join(chapters),
        "documents": "\n".join(content),
        "ideas": ideas,
        "diagrams": diagrams,
        "groups": groups,
        "raw_brief": escape(read("START-HERE.md")),
    }
    if set(re.findall(r"\{\{([a-z_]+)\}\}", skeleton)) != set(slots):
        raise ValueError("Check guide template slots")
    return re.sub(r"\{\{([a-z_]+)\}\}", lambda m: slots[m.group(1)], skeleton)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit with an error if the built guide is stale",
    )
    args = parser.parse_args()
    result = build()
    if args.check:
        if result != read(OUTPUT.name):
            raise SystemExit("Open me.html differs. Review edits and rebuild.")
        print(f"Offline handbook current. {len(FILES)} documents.")
    else:
        if OUTPUT.is_symlink():
            raise SystemExit("Refusing symlink.")
        OUTPUT.write_text(result, encoding="utf-8", newline="\n")
        print(f"Built {OUTPUT.name} from {len(FILES)} documents.")
