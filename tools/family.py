#!/usr/bin/env python3
"""A small offline workbench for the four tables. Python 3.10+."""

import sys
import argparse
import csv
import hashlib
import os

# Avoid cache files in the portable toolkit when the command runs.
sys.dont_write_bytecode = True
from archive import (  # noqa: E402
    audit_files,
    capture,
    checked,
    claim,
    digest,
    initialize,
    new_text,
    require,
    review,
    workspace,
)
from reader import build  # noqa: E402
from archive_audit import audit  # noqa: E402


def demo(name):
    """Entirely fictional. A private household and withheld detail exercise the filters."""
    story = (
        "When June Alder rode the Saturday bus through Bell Orchard, her mother, Mara, "
        "was at the wheel. June remembered the seat just behind her as her own. She remembered the fare, too.\n\n"
        "“She used to put out her hand for the fare. I’d give her a button.”\n\n"
        "“It was the same red button every week. She always gave it back.”\n\n"
        "On the back of a photograph someone wrote “Saturday route, 1952.” June thought her first "
        "ride was in 1953. The picture could be a year older than her first trip. Whose handwriting "
        "is on the back?\n"
    )
    body_hash = hashlib.sha256(story.encode("utf-8")).hexdigest()
    people = [
        (
            "P0001",
            "June Alder",
            "Practice alias",
            "family",
            "Private participant memo — BLUEBELL_TEST_NOTE",
        ),
        ("P0002", "Mara Alder", "", "family", ""),
        ("P0003", "Len", "", "family", "Surname unknown. June called him Dad."),
        ("P0004", "Iris Elm", "", "private", "Fictional withheld person."),
    ]
    contents = {
        "print.txt": "Demonstration only. Transcription of the invented print.\nReverse, line 1: Saturday route, 1952.\n",
        "interview.txt": (
            "Fictional transcript of June Alder. No real audio exists.\n"
            "00:11 I held the photograph. The seat behind my mother always felt like mine.\n"
            "00:21 Mara drove the Saturday bus through Bell Orchard. I think I first rode along in 1953.\n"
            "00:33 She used to put out her hand for the fare. I’d give her a button.\n"
            "00:46 It was the same red button every week. She always gave it back.\n"
            "01:10 Dad went by Len. We all called him that.\n"
        ),
        "register.txt": "Fictional family register. Page 4, row 2. June Alder was adopted by Mara Alder.\n",
        "private.txt": "Withheld practice text. BLUEBELL_TEST_ORIGINAL.\n",
    }
    sources = [
        (
            "S0001",
            "The Saturday photograph",
            "Inscription",
            "Family album",
            "Print 4",
            "1952 written on print",
            "Reverse, line 1",
            "",
            "",
            "originals/print.txt",
            "family",
            "Writer unknown. SAMPLE_HIDDEN_ANNOTATION",
        ),
        (
            "S0002",
            "June remembers the bus",
            "Oral history",
            "Practice collection",
            "Recollections",
            "Undated",
            "Recording 1",
            "",
            "",
            "originals/interview.txt",
            "family",
            "Training transcript",
        ),
        (
            "S0003",
            "Family register",
            "Register",
            "Practice collection",
            "Notebook",
            "Undated",
            "Page 4",
            "",
            "",
            "originals/register.txt",
            "family",
            "An invented register",
        ),
        (
            "S0004",
            "Hidden practice letter",
            "Correspondence",
            "Withheld",
            "",
            "",
            "Sheet 1",
            "",
            "",
            "originals/private.txt",
            "private",
            "",
        ),
    ]
    claims = [
        (
            "C0001",
            "P0001",
            "The family print carries the year 1952.",
            "1952",
            "",
            "S0001",
            "Reverse, line 1",
            "Saturday route, 1952.",
            "Confirmed",
            "family",
            "Year in the caption. Date the picture was taken remains open.",
        ),
        (
            "C0002",
            "P0001",
            "June thought she first rode the route in 1953.",
            "1953",
            "Bell Orchard",
            "S0002",
            "00:21",
            "I think I first rode along in 1953.",
            "Family story / Unverified",
            "family",
            "A recollection. Could refer to a later trip.",
        ),
        (
            "C0003",
            "P0001",
            "June remembered the seat just behind her mother as her own.",
            "",
            "Bell Orchard",
            "S0002",
            "00:11–00:21",
            "The seat behind my mother always felt like mine.",
            "Family story / Unverified",
            "family",
            "A first-person account, tied to the photograph.",
        ),
        (
            "C0004",
            "P0002",
            "June recalled Mara driving the Saturday bus.",
            "",
            "Bell Orchard",
            "S0002",
            "00:21",
            "Mara drove the Saturday bus through Bell Orchard.",
            "Family story / Unverified",
            "family",
            "Locate a duty roster for the year.",
        ),
        (
            "C0005",
            "P0001",
            "June recalled her mother Mara driving the Saturday bus.",
            "",
            "Bell Orchard",
            "S0002",
            "00:11–00:21",
            "Mara drove the Saturday bus through Bell Orchard.",
            "Family story / Unverified",
            "family",
            "This shares its source with the account on Mara’s page.",
        ),
        (
            "C0006",
            "P0003",
            "June said she called her father Len.",
            "",
            "",
            "S0002",
            "01:10",
            "Dad went by Len.",
            "Family story / Unverified",
            "family",
            "Name used in the household.",
        ),
        (
            "C0007",
            "P0001",
            "June’s adoption by Mara appears in the family register.",
            "",
            "",
            "S0003",
            "Page 4, row 2",
            "June Alder was adopted by Mara Alder.",
            "Confirmed",
            "family",
            "Explicitly stated in the example register.",
        ),
        (
            "C0009",
            "P0001",
            "June said she paid her mother with a button.",
            "",
            "Bell Orchard",
            "S0002",
            "00:33",
            "She used to put out her hand for the fare. I’d give her a button.",
            "Family story / Unverified",
            "family",
            "June describes their exchange. The actual ticket price is unknown.",
        ),
        (
            "C0010",
            "P0001",
            "June recalled getting the same red button back each week.",
            "",
            "Bell Orchard",
            "S0002",
            "00:46",
            "It was the same red button every week. She always gave it back.",
            "Family story / Unverified",
            "family",
            "One account. Check whether anyone else remembers the button.",
        ),
        (
            "C0008",
            "P0001",
            "BLUEBELL_TEST_PRIVATE_CLAIM",
            "",
            "",
            "S0004",
            "Sheet 1",
            "",
            "Family story / Unverified",
            "private",
            "For a privacy test.",
        ),
    ]
    relationships = [
        (
            "R0001",
            "P0002",
            "adoptive_parent",
            "P0001",
            "S0003",
            "Page 4, row 2",
            "Confirmed",
            "family",
            "Register explicitly records adoption.",
        ),
        (
            "R0002",
            "P0003",
            "parent_unspecified",
            "P0001",
            "S0002",
            "01:10",
            "Family story / Unverified",
            "family",
            "She calls him Dad. No basis to classify further.",
        ),
        (
            "R0003",
            "P0004",
            "other",
            "P0002",
            "S0004",
            "Sheet 1",
            "Family story / Unverified",
            "private",
            "Withheld for this exercise.",
        ),
    ]
    data = {
        "people": people,
        "sources": sources,
        "claims": claims,
        "relationships": relationships,
        "stories": [
            (
                "P0001",
                "The fare was a button",
                "C0001 C0002 C0003 C0005 C0007 C0009 C0010",
                "family",
                body_hash,
            )
        ],
    }
    root = initialize(name, data)
    for filename, body in contents.items():
        new_text(root / "originals" / filename, body)
    new_text(root / "stories/P0001.md", story)
    new_text(
        root / "FICTIONAL.txt",
        "Entirely invented training material. Never import into a real tree.\n",
    )
    tables, warnings = review(root)
    require(not warnings, str(warnings))
    # Only these three authored practice texts can appear in a source drawer.
    practice = {
        "S0001": contents["print.txt"],
        "S0002": contents["interview.txt"],
        "S0003": contents["register.txt"],
    }
    return build(root, tables, "reader.html", practice=practice)


def make_parser():
    p = argparse.ArgumentParser(description="Private family archive • offline tools")
    steps = p.add_subparsers(dest="command", required=True)
    for name, helptext in (
        ("init", "Create a new private workspace"),
        ("demo", "Make a fictional archive and offline reader"),
        ("check", "Check the tables and cited local paths"),
        ("audit", "Write a private two-way coverage report"),
        ("verify", "Rehash files against local capture manifests"),
        ("capture", "Copy a separate intake directory without overwriting"),
        ("claim", "Reserve one job on this computer"),
        ("reader", "Write an offline family review file, never publish"),
        ("hash", "Show the SHA-256 of a file"),
    ):
        c = steps.add_parser(name, help=helptext)
        c.add_argument("folder" if name != "hash" else "file")
        if name == "audit":
            c.add_argument("code")
        if name == "claim":
            c.add_argument("job")
            for arg in ("owner", "question", "scope"):
                c.add_argument("--" + arg, required=True)
        if name == "capture":
            c.add_argument("incoming")
            c.add_argument("batch")
        if name == "reader":
            c.add_argument(
                "filename", help="New file such as edition-01.html under editions/"
            )
            c.add_argument(
                "--reviewed",
                action="store_true",
                required=True,
                help="I have reviewed the fields, audience and permissions for this local preview.",
            )
    return p


def main():
    os.umask(0o077)
    a = make_parser().parse_args()
    if a.command == "init":
        print("New workspace:", initialize(a.folder))
    elif a.command == "demo":
        print("Fictional example:", demo(a.folder))
    elif a.command == "hash":
        p = checked(a.file)
        require(p.is_file(), "Choose a regular file.")
        print(digest(p))
    else:
        root = workspace(a.folder)
        if a.command == "capture":
            print("Manifest:", capture(root, a.incoming, a.batch))
        elif a.command == "claim":
            print("Reserved:", claim(root, a.job, a.question, a.scope, a.owner))
        elif a.command == "verify":
            audit_files(root)
        else:
            tables, warnings = review(root)
            for warning in warnings:
                print("Review:", warning)
            if a.command == "audit":
                print("Private report:", audit(root, tables, warnings, a.code))
            elif a.command == "reader":
                require(
                    not any("cycle" in note for note in warnings),
                    "Resolve the parent cycle before producing a reader.",
                )
                print("Offline file for review:", build(root, tables, a.filename))
            else:
                print(
                    "Table structure passed.",
                    ", ".join(f"{len(v)} {k}" for k, v in tables.items()),
                )
                print("This check cannot verify history, permissions or wording.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, csv.Error, RuntimeError) as exc:
        print(f"Stopped: {exc}", file=sys.stderr)
        raise SystemExit(2)
