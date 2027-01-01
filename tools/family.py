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
        "Ruth Larkin and her son were looking at a photograph of her mother Ada’s farmhouse. The writing on the back read “Our last Sunday at Fox Bend. Sept. 1956.”\n\n"
        "“When they made the lake, how deep was the water over the house?” he asked.\n\n"
        "“Well, the cellar’s down there. You’ve slept in that house.”\n\n"
        "“The one on Mill Hill?”\n\n"
        "“Sure. That little room you slept in, over the kitchen? That was my bedroom down at the Bend.”\n\n"
        "“Did you see them move it?”\n\n"
        "“Dad came and got me out of school. We caught up with them at the feed mill. There was our house, crossways in the road.”\n\n"
        "“Is that the house Grandpa Walt said they moved for a dollar?”\n\n"
        "“Dad told you that? I think the dollar was what Mother paid to buy it back. She was still mad about it when I got married. Said it was her house to start with.”\n\n"
        "Dunn & Sons billed Ada Larkin $485 to move a frame house from Fox Bend to Mill Hill and set it on a foundation. The receipt is dated October 11, 1956. It doesn’t say whether Ada had to buy her own house back.\n"
    )
    body_hash = hashlib.sha256(story.encode("utf-8")).hexdigest()
    people = [
        (
            "P0001",
            "Ruth Larkin",
            "Practice alias",
            "family",
            "Private participant memo — BLUEBELL_TEST_NOTE",
        ),
        ("P0002", "Ada Larkin", "", "family", ""),
        ("P0003", "Walt", "", "family", "Surname unknown. Ruth called him Dad."),
        ("P0004", "Iris Elm", "", "private", "Fictional withheld person."),
    ]
    contents = {
        "print.txt": (
            "Print 4, reverse. Fictional transcription. Writer unknown.\n"
            "Our last Sunday at Fox Bend. Sept. 1956.\n"
        ),
        "interview.txt": (
            "Fox Bend | Ruth Larkin in conversation with her son\n"
            "They are looking at print 4 in the family album.\n"
            "Fictional interview excerpts. The times are for practice. There is no audio.\n"
            "\n"
            "00:04 Son: Mom, is this Grandma Ada’s place down at Fox Bend?\n"
            "00:08 Ruth: That’s it. See that little window over the kitchen?\n"
            "\n"
            "00:13 Son: When they made the lake, how deep was the water over the house?\n"
            "00:18 Ruth: Well, the cellar’s down there. You’ve slept in that house.\n"
            "\n"
            "00:23 Son: The one on Mill Hill?\n"
            "00:26 Ruth: Sure. That little room you slept in, over the kitchen? That was my bedroom down at the Bend.\n"
            "\n"
            "00:34 Son: Did you see them move it?\n"
            "00:37 Ruth: Dad came and got me out of school. We caught up with them at the feed mill. There was our house, crossways in the road.\n"
            "\n"
            "00:48 Son: Is that the house Grandpa Walt said they moved for a dollar?\n"
            "00:52 Ruth: Dad told you that? I think the dollar was what Mother paid to buy it back. She was still mad about it when I got married. Said it was her house to start with.\n"
        ),
        "register.txt": (
            "Family register, page 4, row 2. Fictional transcription. Writer unknown.\n"
            "Ruth Larkin, adopted by Ada Larkin.\n"
        ),
        "receipt.txt": (
            "Fictional transcription of a receipted bill, one sheet. Line breaks preserved.\n"
            "\n"
            "DUNN & SONS     HOUSE MOVING\n"
            "11 Oct. 1956                          No. 184\n"
            "Mrs. Ada Larkin\n"
            "For moving one frame dwelling, Fox Bend to Mill Hill\n"
            "and setting same on foundation furnished by owner\n"
            "Porch excluded.\n"
            "Moving and setting                 $485.00\n"
            "Paid in full                        E. Dunn\n"
        ),
        "private.txt": "Withheld practice text. BLUEBELL_TEST_ORIGINAL.\n",
    }
    sources = [
        (
            "S0001",
            "The Fox Bend photograph",
            "Inscription",
            "Family album",
            "Print 4",
            "Undated",
            "Back, line 1",
            "",
            "",
            "originals/print.txt",
            "family",
            "Writer unknown. SAMPLE_HIDDEN_ANNOTATION",
        ),
        (
            "S0002",
            "Ruth and her son",
            "Oral history",
            "Family papers",
            "Interview excerpts",
            "Undated",
            "Transcript 1",
            "",
            "",
            "originals/interview.txt",
            "family",
            "Fictional practice transcript",
        ),
        (
            "S0003",
            "Family register",
            "Register",
            "Family papers",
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
        (
            "S0005",
            "Dunn & Sons",
            "Mover’s receipt",
            "Family papers",
            "Household accounts",
            "11 Oct 1956",
            "Bill 184",
            "",
            "",
            "originals/receipt.txt",
            "family",
            "A single bill mentioned on two pages.",
        ),
    ]
    claims = [
        (
            "C0001",
            "P0001",
            "The caption on the back of print 4 names Fox Bend and September 1956.",
            "",
            "Fox Bend",
            "S0001",
            "Back, line 1",
            "Our last Sunday at Fox Bend. Sept. 1956.",
            "Confirmed",
            "family",
            "We don’t know who wrote the caption, when the picture was taken or when the water rose.",
        ),
        (
            "C0002",
            "P0001",
            "Ruth and her son identified print 4 as a picture of Ada’s place at Fox Bend.",
            "",
            "Fox Bend",
            "S0002",
            "00:04 and 00:08",
            "Son: Mom, is this Grandma Ada’s place down at Fox Bend?\n00:08 Ruth: That’s it. See that little window over the kitchen?",
            "Family story / Unverified",
            "family",
            "Ruth agreed with her son. We have a transcript and a drawing, with no photograph to inspect.",
        ),
        (
            "C0003",
            "P0001",
            "Ruth said the cellar was under the lake and her son had slept in the house.",
            "",
            "Fox Bend",
            "S0002",
            "00:13 and 00:18",
            "Well, the cellar’s down there. You’ve slept in that house.",
            "Family story / Unverified",
            "family",
            "The question assumed the entire house went under. Ruth singled out the cellar.",
        ),
        (
            "C0004",
            "P0002",
            "A mover’s bill in Ada’s name records a $485 charge for moving a frame house and setting it on a foundation.",
            "11 Oct 1956",
            "Fox Bend to Mill Hill",
            "S0005",
            "Lines 2–8",
            "Moving and setting                 $485.00\nPaid in full                        E. Dunn",
            "Confirmed",
            "family",
            "The date is on the receipt. There’s no separate date for the move and no purchase price here.",
        ),
        (
            "C0005",
            "P0001",
            "Ruth remembered her son sleeping on Mill Hill in the bedroom she’d had at Fox Bend.",
            "",
            "Mill Hill",
            "S0002",
            "00:23 and 00:26",
            "Sure. That little room you slept in, over the kitchen? That was my bedroom down at the Bend.",
            "Family story / Unverified",
            "family",
            "The question names Mill Hill. Ruth’s answer connects the room over the kitchen to both places.",
        ),
        (
            "C0006",
            "P0003",
            "Ruth’s son called his grandfather Walt. Ruth called him Dad.",
            "",
            "",
            "S0002",
            "00:48 and 00:52",
            "Is that the house Grandpa Walt said they moved for a dollar?\n00:52 Ruth: Dad told you that?",
            "Family story / Unverified",
            "family",
            "We have no last name for Walt. We don’t know whether he and Ada were married or how he became Ruth’s father.",
        ),
        (
            "C0007",
            "P0001",
            "The family register names Ada as Ruth’s adoptive mother.",
            "",
            "",
            "S0003",
            "Page 4, row 2",
            "Ruth Larkin, adopted by Ada Larkin.",
            "Confirmed",
            "family",
            "The words “adopted by” are on the same line as both names.",
        ),
        (
            "C0009",
            "P0001",
            "Ruth’s father took her out of school. They saw the house across the road by the feed mill.",
            "",
            "",
            "S0002",
            "00:34 and 00:37",
            "Dad came and got me out of school. We caught up with them at the feed mill. There was our house, crossways in the road.",
            "Family story / Unverified",
            "family",
            "The receipt gives the endpoints. Only Ruth describes the stop by the mill.",
        ),
        (
            "C0010",
            "P0001",
            "Ruth’s son asked if this was the house Walt said they moved for a dollar.",
            "",
            "",
            "S0002",
            "00:48",
            "Is that the house Grandpa Walt said they moved for a dollar?",
            "Family story / Unverified",
            "family",
            "We have the son’s recollection. Walt doesn’t speak in the transcript, and his grandson isn’t sure which house he meant.",
        ),
        (
            "C0011",
            "P0001",
            "Ruth thought her mother paid a dollar to buy back the house.",
            "",
            "",
            "S0002",
            "00:52",
            "Dad told you that? I think the dollar was what Mother paid to buy it back. She was still mad about it when I got married. Said it was her house to start with.",
            "Family story / Unverified",
            "family",
            "The words “I think” matter. Look for the agreement that let Ada keep or buy the building.",
        ),
        (
            "C0012",
            "P0001",
            "A mover’s receipt dated October 11, 1956, records $485 for a move between the two places Ruth and her son named.",
            "11 Oct 1956",
            "Fox Bend to Mill Hill",
            "S0005",
            "Lines 2–8",
            "Moving and setting                 $485.00",
            "Confirmed",
            "family",
            "This is the same bill shown on Ada’s page. It excludes the porch. The foundation came from the owner.",
        ),
        (
            "C0013",
            "P0001",
            "The dwelling on the receipt was probably Ruth’s childhood home.",
            "",
            "Fox Bend to Mill Hill",
            "S0005",
            "Lines 3–5",
            "Mrs. Ada Larkin\nFor moving one frame dwelling, Fox Bend to Mill Hill",
            "Probable",
            "family",
            "The name and both places match. Another dwelling could fit. Look for a parcel number or a photograph of the house on Mill Hill.",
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
            "00:48 and 00:52",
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
                "The bedroom over the kitchen",
                "C0001 C0002 C0007 C0003 C0005 C0009 C0010 C0011 C0012 C0013",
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
    # Only these four authored practice texts can appear in a source drawer.
    practice = {
        "S0001": contents["print.txt"],
        "S0002": contents["interview.txt"],
        "S0003": contents["register.txt"],
        "S0005": contents["receipt.txt"],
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
