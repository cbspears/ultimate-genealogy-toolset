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
        "On Saturdays Mara Alder drove the bus out through Bell Orchard. Her daughter June thought it was 1953 when she first rode along.\n\n"
        "“Right behind my mother,” June said when the interviewer asked where she sat. “There was a split in that seat. I used to sit there and pick the stuffing out of it.”\n\n"
        "“Did you have to pay?”\n\n"
        "“Well, she’d hold her hand out for the fare, same as she did for anybody else. I’d put a button in it.”\n\n"
        "“Where’d you get all those buttons?”\n\n"
        "“Oh, it was the same red button every week. She’d give it back to me when I got off.”\n"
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
        "print.txt": "Album, print 4 | Fictional transcription of the back. Hand unknown.\nReverse, line 1: Saturday route, 1952.\n",
        "interview.txt": (
            "The Saturday route | Excerpts from an interview with June Alder\n"
            "Fictional practice transcript. The times are invented. There is no audio.\n\n"
            "00:08 Interviewer: Where did you sit on the bus?\n"
            "00:11 June: Right behind my mother. There was a split in that seat. I used to sit there and pick the stuffing out of it.\n\n"
            "00:19 Interviewer: When did Mara drive?\n"
            "00:21 June: Saturdays. She drove out through Bell Orchard on Saturdays. I think it was 1953 when I started going with her.\n\n"
            "00:30 Interviewer: Did you have to pay?\n"
            "00:33 June: Well, she’d hold her hand out for the fare, same as she did for anybody else. I’d put a button in it.\n\n"
            "00:43 Interviewer: Where’d you get all those buttons?\n"
            "00:46 June: Oh, it was the same red button every week. She’d give it back to me when I got off.\n\n"
            "01:06 Interviewer: And your dad, what should I put down for him?\n"
            "01:10 June: Dad went by Len. I called him Len half the time myself.\n"
        ),
        "register.txt": (
            "Family register, page 4, row 2 | Fictional transcription. Hand unknown.\n"
            "June Alder, adopted by Mara Alder.\n"
        ),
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
            "The note on the back of print 4 reads “Saturday route, 1952.”",
            "1952",
            "",
            "S0001",
            "Reverse, line 1",
            "Saturday route, 1952.",
            "Confirmed",
            "family",
            "We have the words from the back. We haven’t seen the front or learned who wrote on it.",
        ),
        (
            "C0002",
            "P0001",
            "June put her first ride in 1953, as best she could remember.",
            "1953",
            "Bell Orchard",
            "S0002",
            "00:21",
            "I think it was 1953 when I started going with her.",
            "Family story / Unverified",
            "family",
            "“I think” leaves the year open. June was trying to date her first ride. Nobody asked her to date the photograph.",
        ),
        (
            "C0003",
            "P0001",
            "June sat behind her mother and picked at the stuffing through a split in the seat.",
            "",
            "Bell Orchard",
            "S0002",
            "00:11",
            "Right behind my mother. There was a split in that seat. I used to sit there and pick the stuffing out of it.",
            "Family story / Unverified",
            "family",
            "June describes where she sat. Nobody says she was in the photograph.",
        ),
        (
            "C0004",
            "P0002",
            "June remembered Mara driving out through Bell Orchard on Saturdays.",
            "",
            "Bell Orchard",
            "S0002",
            "00:19 and 00:21",
            "Saturdays. She drove out through Bell Orchard on Saturdays.",
            "Family story / Unverified",
            "family",
            "The interviewer supplies Mara’s name. A driver’s roster might tell us which dates she worked.",
        ),
        (
            "C0005",
            "P0001",
            "When the interviewer asked about Mara, June described the Saturday run through Bell Orchard.",
            "",
            "Bell Orchard",
            "S0002",
            "00:19 and 00:21",
            "Saturdays. She drove out through Bell Orchard on Saturdays.",
            "Family story / Unverified",
            "family",
            "This is the same conversation quoted on Mara’s page. The family register names Mara as June’s adoptive mother.",
        ),
        (
            "C0006",
            "P0003",
            "June called her dad Len about half the time.",
            "",
            "",
            "S0002",
            "01:10",
            "Dad went by Len. I called him Len half the time myself.",
            "Family story / Unverified",
            "family",
            "We know what June called him. We don’t know whether Len was short for anything.",
        ),
        (
            "C0007",
            "P0001",
            "The family register names Mara as June’s adoptive mother.",
            "",
            "",
            "S0003",
            "Page 4, row 2",
            "June Alder, adopted by Mara Alder.",
            "Confirmed",
            "family",
            "The words “adopted by” are on the same line as both names.",
        ),
        (
            "C0009",
            "P0001",
            "When her mother held out her hand for the fare, June put a button in it.",
            "",
            "Bell Orchard",
            "S0002",
            "00:30 and 00:33",
            "Well, she’d hold her hand out for the fare, same as she did for anybody else. I’d put a button in it.",
            "Family story / Unverified",
            "family",
            "June was talking about what she handed her mother. We don’t know what other riders paid.",
        ),
        (
            "C0010",
            "P0001",
            "June got the button back when she stepped off the bus. She used the same red one every week.",
            "",
            "Bell Orchard",
            "S0002",
            "00:43 and 00:46",
            "Oh, it was the same red button every week. She’d give it back to me when I got off.",
            "Family story / Unverified",
            "family",
            "At 00:43 the interviewer assumed June needed a supply of buttons. June had just the one.",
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
                "What June paid",
                "C0002 C0003 C0005 C0007 C0009 C0010",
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
