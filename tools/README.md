# Build a small archive on your computer

[Home](../README.md) · [Three tools without Python](../field/README.md) · [Table guide](../guides/04-evidence.md) · [Checks](../CHECKS.md)

Use these commands if you want verified file copies, repeatable checks and your own offline family reader. The examples assume you opened a terminal **in the extracted toolkit folder** with [Python](https://www.python.org/downloads/) 3.10 or later. On Windows use `py -3` in place of `python3` if needed. The core tools use only the standard library. FFmpeg is optional for video stills. Tesseract is optional for reading printed pages.

Choose ordinary local folders you control, away from shared or synced folders. In these commands `..` means one folder above the kit. You can use a quoted absolute path instead. Keep each real project outside this kit and any Git checkout. The programs refuse common checkout locations, symlinks and existing output names. If a system shortcut fails, supply the actual physical folder.

## 1. Rehearse with the house at Fox Bend

```sh
python3 tools/selftest.py
python3 tools/family.py demo ../Practice
python3 tools/family.py check ../Practice
python3 tools/family.py audit ../Practice rehearsal-1
```

Open `../Practice/reader.html` in a browser. Compare its three visible people to the four rows in `people.csv`. The hidden row and the word `BLUEBELL_TEST` should be absent even if you view the page source. Follow C0012. Expand **Read the fictional source** and compare the bill with Ruth’s explanation at C0011. Both the transcript and the receipt are in `originals/`. Only the original demo embeds teaching passages. The normal reader command leaves out the source texts and private reasons, even if you rebuild the practice family. The rehearsal has invented text in place of actual images and audio. Those text files are placed by hand and will show up in `review/rehearsal-1.csv` as lacking capture manifests. That is intentional.

Try a second edition after inspecting the tables and story.

```sh
python3 tools/family.py reader ../Practice rehearsal-2.html --reviewed
```

Open `../Practice/editions/rehearsal-2.html`. Each command writes to a fresh name. Use a different folder if you repeat the demo. Leave the trial family out of your real archive.

## 2. Start your own

```sh
python3 tools/family.py init ../MyArchive
```

This makes [five tables](../blank/), a handoff and folders for originals, inventories, work, review, stories and editions. You can fill the first four tables in a plain-text editor or a spreadsheet. Import UTF-8 with all columns as **text**. Treat incoming CSV as untrusted, including formulas and filenames. Preserve leading zeros and uncertain dates. Export comma-delimited UTF-8, keep the headings intact and quote cells containing commas, quotes or line breaks. [See a worked example](../examples/case.md).

## 3. Copy a batch without overwriting it

Make a separate folder named `Incoming` beside `MyArchive`. Put only the files for this intake there. Include subfolders if helpful. Leave other documents, hidden files and shortcuts out. The command copies every regular file in the folder, including material you may have forgotten. Check the selection.

```sh
python3 tools/family.py capture ../MyArchive ../Incoming roll-1
python3 tools/family.py verify ../MyArchive
```

Look for `originals/roll-1/` and `inventory/roll-1.csv`. File bytes and relative names are preserved. The manifest records byte counts, SHA-256 and UTC capture times. Record the original context, file dates and permissions separately. Repeated bytes are kept. Claims and sources are never inferred from filenames.

`verify` rechecks files **listed in capture manifests**. It reports other files separately. A count of zero means no captured files were verified. Manually added files need a separate receipt. A matching local manifest cannot replace an independent backup. If an operation stops, leave the partial folder for review and retry with a new batch code. Compare both sets before doing anything with earlier files.

For batch, review and job codes start with a lowercase letter. Use up to 48 letters, digits, hyphens or underscores. Avoid reserved device names.

## 4. Give a fact a return address

For the first item, choose permanent IDs in the format P0001, S0001, C0001 and R0001. Look for earlier IDs first. Avoid reusing codes. Begin with `private` in every sharing field.

- `people.csv` names each person once. Keep similar names separate until you can establish identity.
- `sources.csv` describes the item actually examined. A local path uses forward slashes, such as `originals/roll-1/front.jpg`. A memory may lack a file. Supply a meaningful locator such as a dated visit and note number.
- `claims.csv` joins a person to one narrow statement and one source. Add another row for an independent reading. Record the words, page or time, grade and reason.
- `relationships.csv` joins two people with evidence for that particular relationship. Write parent to child. [The agent brief](../START-HERE.md) lists roles and grades. Choose `parent_unspecified` if that is all the evidence warrants.

Run after editing.

```sh
python3 tools/family.py check ../MyArchive
python3 tools/family.py audit ../MyArchive review-1
```

Open `review/review-1.csv` privately. Check errors first. A cited missing file, malformed row, unknown ID, changed enrolled story or confirmed parent cycle stops the check. If the original has never been available, leave `local_file` blank and describe the restriction. Keep prior evidence of lost files. A warning about a possible cycle requires review before building the reader. Warnings about similar names or missing stories do not require a new relative or an invented story.

The audit compares files under `originals/` with the source register, inventory, claims, people, links and story entries. It flags some literal private names in material marked for family use. It cannot detect every alias, identifying clue, unsupported sentence, missing page, quoted third person or lack of consent.

## 5. Give someone a story

This part is optional. Write a short, reviewed piece in `stories/P0001.md`, using the correct person’s ID. Keep one blank line between paragraphs. The reader treats it as literal text and escapes markup. Include the relationship and setting when known. Follow each line back to a claim about the same person.

```sh
python3 tools/family.py hash ../MyArchive/stories/P0001.md
```

Add the row to `stories.csv` with the person ID, title, space-separated claim IDs, sharing decision and the printed hash. One story per person. Every change to the bytes, even a change in line endings, needs a fresh reading and a new hash. Keep a dated earlier version in `review/`. Avoid dangling claim IDs. The hash checks text bytes only. Review edits to the title, cited rows and permissions separately.

## 6. Make a file to read together

Review each field and mark only permitted rows `family`. Blank and `private` both stay hidden. A person needs a cleared name. A relationship also needs its row, source and both endpoints. A claim needs the person and source. A story needs every cited claim and dependency. **All cleared claims and relationships can appear**, including ones not used by a story.

```sh
python3 tools/family.py check ../MyArchive
python3 tools/family.py audit ../MyArchive review-2
```

Read the report and review names embedded in free text, source titles and places. Check the terms for each participant and item. Only after that review, request the local edition.

```sh
python3 tools/family.py reader ../MyArchive edition-01.html --reviewed
```

Open `editions/edition-01.html`. The file carries the visible names, IDs, story, claim text, dates, places, roles, confidence, locators, source titles and kinds. Private annotations, raw originals and local paths are omitted. Every visible profile is present in the file even when the screen shows one person. There is **no password** on this output. Inspect the file and keep it private. The option acknowledges your review. It does not publish, upload, redact or grant permission.

## Reserve one job

```sh
python3 tools/family.py claim ../MyArchive route-01 --owner reader --question "Which route did the photo show?" --scope "One approved page. Record unknowns and stop."
```

This creates `work/route-01/` with a brief, search log and return form. It reserves a local name once. You still need to assign the work and compare results. Multiple computers need a shared coordinator. No command launches an agent, connects to an account or schedules work. [Agent workflow](../guides/08-agents.md)

## Recover stills

Use [Page Catcher](../field/page-catcher.html) first. To make fresh PNG stills from the trusted source movie, install [FFmpeg](https://ffmpeg.org/download.html) separately if desired. Extract `frames.csv` from the saved ZIP, or fill in [the plan](../forms/frames.csv) yourself. Use a new output folder and one video per plan.

```sh
python3 tools/frames.py ../Notebook.mp4 ../frames.csv ../Stills-1
```

Use distinct simple page IDs and nonoverlapping intervals in decimal seconds. Each chosen time must be at or after the start and strictly before the end. A repeated view may need its own interval. Check the first, middle and last frames against the video. A browser and FFmpeg can land on slightly different frames. The output `frames-captured.csv` records the requested times and file hashes. Neither the frame tool nor Page Catcher transcribes a page. Use [the page guide](../guides/02-pages.md) for the reading and review.

## Draft a reading of printed pages

You can try the entire route on the imaginary notebook in [Page Catcher](../field/page-catcher.html). Keep all four sides, choose **Save pages** and unpack the ZIP into a new private folder called `Selection` next to this kit. Leave its filenames and `pages.csv` unchanged. Install [Tesseract](https://github.com/tesseract-ocr/tesseract) and an appropriate language model separately. Then run the following locally.

```sh
tesseract --list-langs
python3 tools/print_ocr.py ../Selection ../Draft-1 --language eng
```

Compare `reading.txt` with the selected JPEGs. Each side also has a raw text file. The index `drafts.csv` connects these to the frame numbers, times, language and hashes. A missing original digest means the browser did not supply one. Check that image separately. The script stops on a changed image with a recorded digest. It never uploads a page.

Try a few printed pages at a time. Watch for headings, marginal notes, merged columns, faint numbers and text recognized on an otherwise blank page. On the practice reverse even the label is readable. An empty result tells you only what the machine found. For cursive, use the [literal reading method](../guides/02-pages.md). Keep human corrections separate.

## Where help belongs

Read the last error and the named file locally. Reproduce it with the practice case or an invented row before asking for help. Leave real names, paths, recordings, URLs, private reports and browser logs out of bug reports.
