#!/usr/bin/env python3
"""Make a set of review stills from one trusted local notebook video. Optional FFmpeg required."""

import sys
import argparse
import csv
import os
import re
import shutil
import subprocess
from decimal import Decimal
from pathlib import PureWindowsPath

# Avoid cache files in the portable toolkit when the command runs.
sys.dont_write_bytecode = True
from archive import checked, fresh, require, digest, rows_of, write_csv  # noqa: E402


def seconds(val):
    require(
        re.fullmatch(r"[0-9]{1,6}(\.[0-9]{1,6})?", val),
        "Use plain nonnegative decimal seconds.",
    )
    return Decimal(val)


def run(video, plan, output):
    source = checked(video)
    records = checked(plan)
    require(
        source.is_file()
        and source.suffix.lower() in (".mp4", ".m4v", ".mov", ".mkv", ".webm", ".avi"),
        "Choose one trusted local MP4, M4V, MOV, MKV, WebM or AVI.",
    )
    require(records.is_file(), "Choose a CSV frame plan.")
    ff = shutil.which("ffmpeg")
    require(
        ff,
        "FFmpeg is optional. Use a video player to export frames manually, or make FFmpeg available.",
    )
    rows = []
    seen = set()
    prev = Decimal("0")
    for where, row in rows_of(records, "page_id,start_s,pick_s,end_s"):
        key = row["page_id"]
        require(
            re.fullmatch("[A-Za-z0-9][A-Za-z0-9_-]{0,47}", key)
            and not PureWindowsPath(key).is_reserved()
            and key.casefold() not in seen,
            f"{where}: choose a distinct short page ID with letters, digits, _ or -.",
        )
        a, t, b = [seconds(row[x]) for x in ("start_s", "pick_s", "end_s")]
        require(
            prev <= a <= t < b,
            f"{where}: require nonoverlapping ordered intervals and a pick inside each interval.",
        )
        prev = b
        seen.add(key.casefold())
        rows.append(row)
    require(rows, "No pages in the plan.")
    sha = digest(source)
    out = fresh(output)
    result = []
    for row in rows:
        pic = out / (row["page_id"] + ".png")
        subprocess.run(
            [
                ff,
                "-nostdin",
                "-v",
                "error",
                "-n",
                "-protocol_whitelist",
                "file",
                "-ss",
                row["pick_s"],
                "-i",
                str(source),
                "-map",
                "0:v:0",
                "-frames:v",
                "1",
                "-map_metadata",
                "-1",
                "-update",
                "1",
                str(pic),
            ],
            check=True,
        )
        require(
            pic.is_file() and pic.stat().st_size > 8,
            f"No still produced at {row['pick_s']}. Check time and file.",
        )
        result.append(
            [
                row["page_id"],
                row["start_s"],
                row["pick_s"],
                row["end_s"],
                pic.name,
                digest(pic),
                sha,
                "needs review",
            ]
        )
    require(
        digest(source) == sha,
        "Source changed during capture. Review before using any frames.",
    )
    write_csv(
        out / "frames-captured.csv",
        "page_id,start_s,pick_s,end_s,file,sha256,video_sha256,status",
        result,
    )
    print(
        f"{len(result)} stills in {out}. Check sequence, focus, omissions and chosen times against the video."
    )


if __name__ == "__main__":
    os.umask(0o077)
    ap = argparse.ArgumentParser(description=__doc__)
    for n in ("video", "plan", "output"):
        ap.add_argument(n)
    try:
        args = ap.parse_args()
        run(args.video, args.plan, args.output)
    except (ValueError, OSError, csv.Error, subprocess.SubprocessError) as exc:
        print(f"Stopped: {exc}", file=sys.stderr)
        sys.exit(2)
