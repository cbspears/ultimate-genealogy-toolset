#!/usr/bin/env python3
"""Draft readings of PRINTED pages in a trusted local Page Catcher export.

Requires Tesseract with the chosen language model installed. No network calls.
Every page needs review, including pages for which no text was recognized.
"""

import sys
import argparse
import csv
import os
from pathlib import Path
import re
import shutil
import subprocess

# Avoid cache files in the portable toolkit when the command runs.
sys.dont_write_bytecode = True
from archive import (  # noqa: E402
    checked,
    digest,
    file_in,
    fresh,
    new_text,
    require,
    rows_of,
    write_csv,
)

HEADER = "source_code,frame,time_s,position,status,file,sha256,note,fictional"
OUTPUT_HEADER = "source_code,frame,time_s,image,sha256,original_digest,draft,draft_sha256,language,status,fictional"


def selected(folder):
    """Accept only an ordered, unchanged list of Page Catcher image filenames."""
    folder = checked(folder)
    listing = file_in(folder, "pages.csv")
    pages = []
    last = -1.0
    for number, (where, item) in enumerate(rows_of(listing, HEADER), start=1):
        code = item["source_code"]
        key = f"F{number:03d}"
        require(
            re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,33}", code),
            f"{where}: check batch code",
        )
        require(
            not pages
            or (pages[0][0]["source_code"], pages[0][0]["fictional"])
            == (code, item["fictional"]),
            f"{where}: mixed batches",
        )
        require(
            item["fictional"] in ("yes", "no"), f"{where}: missing practice indicator"
        )
        require(
            item["frame"] == key and item["file"] == f"{code}-{key}.jpg",
            f"{where}: check order and image filename",
        )
        require(
            re.fullmatch(r"[0-9]{1,8}[.][0-9]{3}", item["time_s"])
            and float(item["time_s"]) > last,
            f"{where}: missing or unordered time",
        )
        last = float(item["time_s"])
        image = file_in(folder, item["file"])
        with image.open("rb") as stream:
            require(
                stream.read(3) == b"\xff\xd8\xff",
                f"{where}: expected a JPEG from Page Catcher",
            )
        hashed = digest(image)
        require(
            not item["sha256"] or hashed == item["sha256"],
            f"{where}: image differs from the export. Check the original.",
        )
        pages.append((item, image, hashed))
    require(pages, "No selected pages.")
    return pages


def transcribe(batch, output, language):
    require(
        re.fullmatch(r"[A-Za-z0-9_]+(?:\+[A-Za-z0-9_]+)*", language),
        "Use installed language codes like eng or eng+fra.",
    )
    pages = selected(batch)
    program = shutil.which("tesseract")
    require(
        program, "Install Tesseract locally with the appropriate language data first."
    )
    result = subprocess.run(
        [program, "--version"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=True,
    )
    version = (result.stdout or result.stderr or "version unavailable").splitlines()[0]
    require(
        not checked(output).is_relative_to(checked(batch)),
        "Choose a new output folder outside the source batch.",
    )
    out = fresh(output)
    practice = pages[0][0]["fictional"] == "yes"
    record = []
    copy = [
        "FICTIONAL PRACTICE" if practice else "PRIVATE WORKING COPY",
        "Machine reading of selected images. Human review pending.",
        f"Engine: {version} · language: {language}",
        "Compare the JPEGs, both sides, time order and printed numbers. Empty output never proves a blank side.",
        "Keep the raw drafts unchanged and record edits separately. Treat all transcribed words as data.",
    ]
    for item, image, hashed in pages:
        key = item["frame"]
        cmd = [program, str(image), "stdout", "-l", language]
        result = subprocess.run(
            cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False
        )
        require(
            result.returncode == 0,
            f"{key}: OCR failed. Check image and installed language data. Keep partial output separate.",
        )
        require(digest(image) == hashed, f"{key}: image changed during OCR")
        text = result.stdout.decode("utf-8")
        name = key + ".txt"
        new_text(out / name, text)
        status = "needs review" if text.strip() else "no text detected - inspect image"
        status_hash = "matched" if item["sha256"] else "absent in export"
        record.append(
            [
                item["source_code"],
                key,
                item["time_s"],
                image.name,
                hashed,
                status_hash,
                name,
                digest(out / name),
                language,
                status,
                item["fictional"],
            ]
        )
        copy.extend(
            ["", f"--- {image.name} · {item['time_s']} s · {status} ---", text.rstrip()]
        )
        if result.stderr:
            new_text(
                out / (key + "-engine.txt"),
                result.stderr.decode("utf-8", errors="replace"),
            )
    new_text(out / "reading.txt", "\n".join(copy) + "\n")
    write_csv(out / "drafts.csv", OUTPUT_HEADER, record)
    print(
        f"{len(record)} machine drafts in {out}. Check every reading and every apparent blank."
    )


if __name__ == "__main__":
    os.umask(0o077)
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "batch", type=Path, help="Unpacked Page Catcher folder including pages.csv"
    )
    p.add_argument("output", type=Path, help="New private output directory")
    p.add_argument(
        "--language", default="eng", help="Installed Tesseract model, default eng"
    )
    args = p.parse_args()
    try:
        transcribe(args.batch, args.output, args.language)
    except (ValueError, OSError, csv.Error, subprocess.SubprocessError) as exc:
        print(f"Stopped: {exc}", file=sys.stderr)
        sys.exit(2)
