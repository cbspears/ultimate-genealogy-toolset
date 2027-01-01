#!/usr/bin/env python3
"""Offline smoke tests and intentional failure tests with invented data in a temporary folder."""

import csv
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

# Avoid cache files in the portable toolkit when the command runs.
sys.dont_write_bytecode = True
from archive import HEADERS, KIT, review  # noqa: E402

TOOL = KIT / "tools/family.py"


class Test(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.start = Path(self.tmp.name).resolve()
        self.work = self.start / "Family"
        self.inbox = self.start / "Input"
        self.inbox.mkdir()
        self.f("demo", self.work)

    def f(self, *args, fail=False):
        result = subprocess.run(
            [sys.executable, "-B", str(TOOL), *map(str, args)],
            capture_output=True,
            text=True,
        )
        self.assertEqual(
            result.returncode, 2 if fail else 0, result.stdout + result.stderr
        )
        return result.stderr if fail else result.stdout

    def change(self, key, editor):
        path = self.work / (key + ".csv")
        with path.open(encoding="utf8", newline="") as file:
            rows = list(csv.reader(file))
        editor(rows)
        with path.open("w", encoding="utf8", newline="") as file:
            csv.writer(file).writerows(rows)

    def edition(self, filename="issue.html"):
        self.f("reader", self.work, filename, "--reviewed")
        return (self.work / "editions" / filename).read_text(encoding="utf8")

    def test_headers_init_and_no_overwrite(self):
        p = self.start / "new"
        self.f("init", p)
        for key, expected in HEADERS.items():
            self.assertEqual((p / (key + ".csv")).read_text().strip(), expected)
        self.f("check", p)
        self.f("init", p, fail=True)
        self.f("reader", p, "a.html", "--reviewed", fail=True)
        (p / "stories.csv").unlink()
        self.f("check", p)

    def test_capture_preserves_bytes_and_detects_damage(self):
        for n in ("a.jpg", "b.jpg", "Été 03.tif"):
            (self.inbox / n).write_bytes(b"not a real photo")
        self.assertIn(
            "sequences: 2", self.f("capture", self.work, self.inbox, "roll-1")
        )
        self.f("verify", self.work)
        self.f("capture", self.work, self.inbox, "roll-1", fail=True)
        (self.work / "originals/roll-1/a.jpg").write_bytes(b"other test bytes")
        self.assertIn("Copy changed", self.f("verify", self.work, fail=True))
        self.assertEqual((self.inbox / "a.jpg").read_bytes(), b"not a real photo")

    def test_coverage_audit(self):
        (self.work / "originals/spare.txt").write_text("No source yet.")
        (self.work / "stories/missing.md").write_text("Not enrolled.")
        self.change(
            "sources",
            lambda a: a.append(
                [
                    "S0009",
                    "Unused",
                    "Memory",
                    "",
                    "",
                    "",
                    "Day one",
                    "",
                    "",
                    "",
                    "private",
                    "",
                ]
            ),
        )
        self.change("claims", lambda a: a[1].__setitem__(2, "Iris Elm appeared here."))
        self.f("audit", self.work, "test-1")
        s = (self.work / "review/test-1.csv").read_text()
        for a in [
            "original absent from sources",
            "spare.txt",
            "story file not enrolled",
            "source not yet used",
            "S0009",
            "check private name",
        ]:
            self.assertIn(a, s)
        self.f("audit", self.work, "test-1", fail=True)

    def test_unsafe_inputs(self):
        self.f("capture", self.work, self.work, "job", fail=True)
        self.f("capture", self.work, self.inbox, "../unsafe", fail=True)
        self.f("reader", self.work, "../leak.html", "--reviewed", fail=True)
        self.f("reader", self.work, "a.html", fail=True)
        (self.inbox / ".hidden").write_text("x")
        self.f("capture", self.work, self.inbox, "job", fail=True)
        self.assertFalse((self.work / "originals/job").exists())

    def test_separate_work_area(self):
        from archive import private_target

        with self.assertRaisesRegex(ValueError, "outside the toolkit"):
            private_target(KIT / "real-data")
        self.assertIn(
            "starter kit",
            self.f("capture", self.work, KIT / "forms", "copies", fail=True),
        )
        (self.start / ".git").mkdir()
        (self.start / ".git/HEAD").write_text("ref: refs/heads/main\n")
        self.assertIn("Git checkout", self.f("init", self.start / "NEW", fail=True))
        self.assertIn(
            "Git checkout",
            self.f("reader", self.work, "preview.html", "--reviewed", fail=True),
        )
        self.assertFalse((self.start / "NEW").exists())

    def test_empty_manifest(self):
        from archive import MANIFEST

        (self.work / "inventory/empty.csv").write_text(MANIFEST + "\n")
        self.assertIn("Empty capture manifest", self.f("verify", self.work, fail=True))

    def test_pages_before_recognition(self):
        from print_ocr import HEADER, selected
        from archive import digest, write_csv

        img = self.inbox / "trial-F001.jpg"
        img.write_bytes(b"\xff\xd8\xff" + "test".encode())
        write_csv(
            self.inbox / "pages.csv",
            HEADER,
            [
                [
                    "trial",
                    "F001",
                    "1.800",
                    "",
                    "",
                    "trial-F001.jpg",
                    digest(img),
                    "",
                    "yes",
                ]
            ],
        )
        self.assertEqual(selected(self.inbox)[0][1], img)
        img.write_bytes(b"\xff\xd8\xff" + "other".encode())
        with self.assertRaisesRegex(ValueError, "differs"):
            selected(self.inbox)

    def test_reject_path_in_page_index(self):
        from print_ocr import HEADER, selected
        from archive import write_csv

        write_csv(
            self.inbox / "pages.csv",
            HEADER,
            [["trial", "F001", "1.800", "", "", "../trial-F001.jpg", "", "", "no"]],
        )
        with self.assertRaisesRegex(ValueError, "filename"):
            selected(self.inbox)

    def test_symlink(self):
        try:
            (self.inbox / "link").symlink_to(self.work / "claims.csv")
        except OSError:
            self.skipTest("No permission to create a local symbolic link.")
        self.assertIn(
            "Symbolic", self.f("capture", self.work, self.inbox, "symlink", fail=True)
        )

    def test_master_errors(self):
        for file, idx, new, why in [
            ("claims", 5, "S8383", "missing source"),
            ("people", 0, "P0002", "duplicate"),
            ("relationships", 2, "maybe", "unsupported role"),
            ("relationships", 3, "P0002", "self relationship"),
            ("relationships", 3, "P0909", "missing person"),
            ("sources", 9, "../private.txt", "relative name"),
            ("sources", 9, "originals/missing.jpg", "Missing regular"),
            ("people", 3, "public", "private or family"),
            ("claims", 8, "sure", "invalid confidence"),
        ]:
            path = self.work / (file + ".csv")
            raw = path.read_bytes()

            def edit(a):
                a[1][idx] = new

            self.change(file, edit)
            with self.assertRaisesRegex(ValueError, why):
                review(self.work)
            path.write_bytes(raw)

    def test_cycle(self):
        self.change(
            "relationships",
            lambda a: a.append(
                [
                    "R0099",
                    "P0001",
                    "biological_parent",
                    "P0002",
                    "S0003",
                    "Row 4",
                    "Confirmed",
                    "private",
                    "Synthetic error",
                ]
            ),
        )
        self.assertIn("cycle", self.f("check", self.work, fail=True))

    def test_reserved_work(self):
        args = (
            "claim",
            self.work,
            "bend-1",
            "--owner",
            "ear",
            "--question",
            "What did the dollar pay for?",
            "--scope",
            "One clip",
        )
        self.f(*args)
        brief = self.work / "work/bend-1/BRIEF.md"
        data = brief.read_bytes()
        self.f(*args, fail=True)
        self.assertEqual(brief.read_bytes(), data)

    def test_practice_only_citations_and_parent_directions(self):
        page = (self.work / "reader.html").read_text(encoding="utf-8")
        self.assertIn("<mark>Dad told you that? I think the dollar", page)
        self.assertIn("<mark>Moving and setting                 $485.00</mark>", page)
        self.assertIn("Adoptive parent of Ruth Larkin", page)
        self.assertIn("Adopted by Ada Larkin", page)
        self.assertIn("Parent of Ruth Larkin · type unspecified", page)
        self.assertNotIn("Walt Larkin", page)
        self.assertNotIn("BLUEBELL_TEST", page)
        html = self.edition()
        self.assertNotIn("Read the fictional source", html)
        self.assertNotIn("See that little window over the kitchen?", html)
        self.assertNotIn("on the same line as both names", html)

    def test_rendered_fields(self):
        html = self.edition()
        for absent in (
            "Iris Elm",
            "P0004",
            "S0004",
            "SAMPLE_HIDDEN",
            "BLUEBELL_TEST",
            "originals/",
            "Practice alias",
            "Walt Larkin",
            "Mom, is this Grandma Ada’s place down at Fox Bend?",
        ):
            self.assertNotIn(absent, html)
        for present in (
            "Ruth Larkin",
            "Ada Larkin",
            "Walt",
            "Adoptive parent",
            "type unspecified",
            "1956",
            "$485",
            "00:18",
            "The bedroom over the kitchen",
            "C0007",
        ):
            self.assertIn(present, html)
        self.f("reader", self.work, "issue.html", "--reviewed", fail=True)

    def test_restrict_one_dependency(self):
        self.change("sources", lambda a: a[2].__setitem__(10, ""))
        html = self.edition()
        for s in (
            "S0002",
            "C0002",
            "feed mill",
            "The bedroom over the kitchen",
            "type unspecified",
        ):
            self.assertNotIn(s, html)
        self.assertIn("C0001", html)
        self.change("people", lambda a: a[2].__setitem__(3, "private"))
        html = self.edition("copy.html")
        self.assertNotIn("Ada Larkin", html)
        self.assertNotIn("Adoptive parent", html)
        # A reviewed free-text claim may still name Ada. Human review is indispensable.

    def test_restrict_movers_receipt(self):
        self.change("sources", lambda a: a[5].__setitem__(10, "private"))
        html = self.edition()
        for hidden in (
            "S0005",
            "C0004",
            "C0012",
            "C0013",
            "$485",
            "Dunn &amp; Sons",
            "The bedroom over the kitchen",
        ):
            self.assertNotIn(hidden, html)
        for visible in (
            "C0010",
            "C0011",
            "feed mill",
            "a dollar",
            "Adopted by Ada Larkin",
        ):
            self.assertIn(visible, html)

    def test_cross_person_words_remain_for_human_review(self):
        self.change("people", lambda a: a[2].__setitem__(3, "private"))
        html = self.edition()
        self.assertNotIn('id="P0002"', html)
        self.assertIn("Ada", html)

    def test_html_escaping_and_tamper(self):
        self.change(
            "people", lambda a: a[1].__setitem__(1, "<script>alert(8)</script>")
        )
        html = self.edition()
        self.assertIn("&lt;script&gt;alert", html)
        self.assertNotIn("<script>alert", html)
        story = self.work / "stories/P0001.md"
        self.assertIn(
            hashlib.sha256(story.read_bytes()).hexdigest(), self.f("hash", story)
        )
        story.write_text("Unapproved changes")
        self.assertIn(
            "file changed",
            self.f("reader", self.work, "new.html", "--reviewed", fail=True),
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
