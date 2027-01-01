#!/usr/bin/env python3
"""Offline release checks. Run on a clean copy of the toolkit, with no family data."""

import base64
import csv
import hashlib
from html.parser import HTMLParser
import io
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

# Avoid cache files in the portable toolkit when the command runs.
sys.dont_write_bytecode = True
from archive import HEADERS  # noqa: E402
from build_guide import FILES, GUIDES, OUTPUT, slug  # noqa: E402


def text(name):
    p = ROOT / name
    if p.resolve() != p:
        raise ValueError(f"Unexpected file link: {name}")
    return p.read_text(encoding="utf-8")


def rows(name):
    return list(csv.DictReader(io.StringIO(text(name)), strict=True))


class Page(HTMLParser):
    def __init__(self, content):
        super().__init__()
        self.links = []
        self.ids = set()
        self.csp = ""
        self.templates = set()
        self.views = 0
        self.feed(content)
        self.close()

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if d.get("id"):
            self.ids.add(d["id"])
        if tag == "template" and d.get("data-file"):
            self.templates.add(d["data-file"])
        if tag == "section" and d.get("class") == "idea":
            self.views += 1
        if d.get("http-equiv", "").lower() == "content-security-policy":
            self.csp = d["content"]
        for key in ("href", "src"):
            if d.get(key):
                self.links.append(d[key])


class Kit(unittest.TestCase):
    def test_blank_master_tables_agree(self):
        brief = text("START-HERE.md")
        for key, header in HEADERS.items():
            self.assertEqual(text(f"blank/{key}.csv").strip(), header)
            if key != "stories":
                self.assertIn(f"{key}.csv\n{header}\n", brief)
        for path in (ROOT / "forms").glob("*.csv"):
            values = list(csv.reader(io.StringIO(text(path))))
            self.assertEqual(len(values), 1, path.name)
            self.assertEqual(len(values[0]), len(set(values[0])), path.name)
            self.assertIn(f"]({path.name})", text("forms/README.md"))

    def test_comparison(self):
        projects = rows("research/github-projects.csv")
        self.assertEqual(len(projects), 30)
        self.assertEqual(
            len({r["repository"].casefold() for r in projects}), len(projects)
        )
        article = text("research/github-guides.md")
        for project in projects:
            self.assertRegex(project["revision"], r"^[0-9a-f]{40}$")
            prefix = f"https://github.com/{project['repository']}/blob/{project['revision']}/"
            for url in [project["readme"], project["additional_file"]]:
                if url:
                    self.assertTrue(url.startswith(prefix))
                    self.assertIn(f"]({url})", article)
            for key in ("focus", "documented_pattern", "design_lesson"):
                self.assertIn(project[key], article)
        self.assertEqual(sum(bool(r["additional_file"]) for r in projects), 17)

    def test_design_register_and_sketches(self):
        ideas = rows("research/designs.csv")
        self.assertEqual([r["id"] for r in ideas], [f"V{i:02d}" for i in range(1, 61)])
        self.assertEqual(len({r["group"] for r in ideas}), 6)
        self.assertTrue(all(all(r.values()) for r in ideas))
        labels = {row["id"]: row["view"] for row in ideas}
        artids = []
        for key in ["relationships", "stories", "album"]:
            data = text(f"assets/{key}.svg")
            ET.fromstring(data)
            self.assertNotRegex(data, r"(?:https?:)?//(?!www\.w3\.org/)|<script")
            for k in re.findall(r">(V\d\d)</text>", data):
                self.assertIn(f">{labels[k]}</text>", data)
                artids.append(k)
        self.assertEqual(len(set(artids)), 12)

    def test_homepage(self):
        readme = text("README.md")
        handbook = text(OUTPUT.name)
        intro, tips = readme.split("## Tips and tricks", 1)
        self.assertIn("paraphrased", intro)
        self.assertIn("breathe life into your ancestors", intro)
        self.assertLess(intro.index("assets/relationships.svg"), intro.index("## ["))
        resources = [
            ("How I ran the project", "research/how-it-ran.md", "#read/method"),
            ("Give this file to an AI", "START-HERE.md", "#read/brief"),
            (
                "Take the field guide with you",
                "print/field-guide.pdf",
                "print/field-guide.pdf",
            ),
        ]
        self.assertEqual(
            re.findall(r"^## \[([^]]+)\]\(([^)]+)\)$", intro, re.M),
            [(label, source) for label, source, _ in resources],
        )
        for label, _, link in resources:
            self.assertIn(
                f'<h2 id="{slug(label)}"><a href="{link}">{label}</a></h2>',
                handbook,
            )
        for target in ("album-log", "page-catcher", "listening-room"):
            self.assertIn("field/" + target + ".html", tips.split("\n## ", 1)[0])
        charts = re.findall(r">(V\d\d)</text>", text("assets/relationships.svg"))
        self.assertEqual(len(charts), 6)
        home = handbook.split('<section id="home"', 1)[1].split("</section>", 1)[0]
        self.assertEqual(re.findall(r'<a href="#(V\d\d)">', home), charts)
        for key in charts:
            self.assertIn(f'<section class="idea" id="{key}"', handbook)

    def test_document_links(self):
        self.assertEqual(len(GUIDES), 11)
        self.assertEqual(len(set(FILES.values())), len(FILES))
        for name in FILES:
            page = text(name)
            for match in re.finditer(r"\]\(([^)\s]+)\)", page):
                dest = urlsplit(match.group(1))
                if dest.scheme == "https":
                    self.assertIsNotNone(dest.hostname)
                    self.assertIsNone(dest.username)
                    continue
                self.assertFalse(dest.scheme or dest.netloc)
                path = (
                    (ROOT / name).parent / unquote(dest.path)
                    if dest.path
                    else ROOT / name
                )
                path = path.resolve()
                self.assertTrue(
                    path.is_relative_to(ROOT) and path.exists(), f"{name} → {dest.path}"
                )
                if dest.fragment and path.suffix == ".md":
                    anchors = {
                        slug(h) for h in re.findall(r"^#+ (.+)$", text(path), re.M)
                    }
                    self.assertIn(dest.fragment, anchors, name)
        numbers = re.findall(r"^### (\d+)[.] ", text("guides/09-prompts.md"), re.M)
        self.assertEqual(numbers, [str(i) for i in range(1, 19)])

    def test_local_browser_files(self):
        names = [
            OUTPUT.name,
            "examples/reader.html",
            "field/album-log.html",
            "field/listening-room.html",
            "field/page-catcher.html",
        ]
        for name in names:
            markup = text(name)
            info = Page(markup)
            self.assertIn("default-src 'none'", info.csp)
            scripts = re.findall(r"<script>(.*?)</script>", markup, re.S)
            self.assertEqual(len(scripts), 1)
            for script in scripts:
                sig = base64.b64encode(
                    hashlib.sha256(script.encode()).digest()
                ).decode()
                self.assertIn(f"'sha256-{sig}'", info.csp, name)
                self.assertNotRegex(
                    script, r"\b(?:fetch|XMLHttpRequest|WebSocket|sendBeacon)\s*\("
                )
            if name == OUTPUT.name:
                self.assertEqual(info.templates, set(FILES))
                self.assertEqual(info.views, 60)
            for link in info.links:
                dst = urlsplit(link)
                if dst.scheme == "https" and name == OUTPUT.name:
                    continue
                self.assertFalse(dst.scheme or dst.netloc, link)
                if dst.path:
                    path = ((ROOT / name).parent / unquote(dst.path)).resolve()
                    self.assertTrue(path.is_relative_to(ROOT) and path.is_file(), link)
                elif dst.fragment.startswith("read/"):
                    doc = dst.fragment.split("/")[1]
                    self.assertIn(doc, FILES.values())
                elif dst.fragment:
                    self.assertIn(dst.fragment, info.ids, name)

    def test_practice_voices(self):
        # Preserve who said what, including the questions and their original times.
        transcript = text("examples/conversation.txt")
        lines = re.findall(r"^(\d+:\d{2}) (.+)$", transcript, re.M)
        self.assertTrue(lines)
        brief = text("START-HERE.md").split("## Practice case", 1)[1]
        self.assertEqual(re.findall(r"^> (\d+:\d{2}) (.+)$", brief, re.M), lines[:4])
        cues = re.findall(
            r'\{a:(\d+),b:([\d.]+),body:"([^"]+)"\}',
            text("field/listening-room.html"),
        )
        self.assertEqual(
            [(f"{int(a) // 60:02d}:{int(a) % 60:02d}", line) for a, _, line in cues],
            lines,
        )
        last = 0.0
        for start, end, _ in cues:
            self.assertLessEqual(last, int(start))
            self.assertLess(int(start), float(end))
            last = float(end)
        story = text("examples/README.md").split("## What the movers charged", 1)[0]
        inscription, *dialogue = re.findall("“([^”]+)”", story)
        self.assertEqual(inscription, text("examples/print.txt").splitlines()[1])
        self.assertEqual(dialogue, [line.split(": ", 1)[1] for _, line in lines[2:]])
        self.assertIn("> Porch excluded.", text("examples/README.md"))
        self.assertIn("Porch excluded.", text("examples/receipt.txt").splitlines())

    def test_practice_reader_is_reproducible(self):
        with tempfile.TemporaryDirectory() as folder:
            demo = Path(folder).resolve() / "demo"
            subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(ROOT / "tools/family.py"),
                    "demo",
                    str(demo),
                ],
                check=True,
                capture_output=True,
            )
            self.assertEqual(
                (demo / "reader.html").read_text(encoding="utf-8"),
                text("examples/reader.html"),
            )
            for source, dest in (
                ("interview", "conversation"),
                ("print", "print"),
                ("register", "register"),
                ("receipt", "receipt"),
            ):
                self.assertEqual(
                    (demo / f"originals/{source}.txt").read_text(encoding="utf-8"),
                    text(f"examples/{dest}.txt"),
                )
            body = (demo / "stories/P0001.md").read_text(encoding="utf-8")
            for p in body.strip().split("\n\n"):
                self.assertIn(p, text("examples/README.md"))

    def test_print_files(self):
        for name in ("visit-card", "field-guide"):
            data = (ROOT / "print" / (name + ".pdf")).read_bytes()
            self.assertTrue(
                data.startswith(b"%PDF-") and data.rstrip().endswith(b"%%EOF")
            )
            self.assertNotIn(b"/EmbeddedFile", data)
            self.assertNotIn(b"/JavaScript", data)


if __name__ == "__main__":
    unittest.main(verbosity=2)
