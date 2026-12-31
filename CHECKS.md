# Checks and limits

[Home](README.md) · [Commands](tools/README.md) · [Agent tests](tests/agent-trials.md) · [Privacy](PRIVACY.md)

Use invented inputs only when testing the software. Never give a test access to a real family folder, credentials or research history.

## Automatic local checks

From the kit root, run with Python 3.10 or later.

```sh
python3 tools/selftest.py
python3 tests/check_kit.py
```

The first suite creates temporary fictional workspaces. It exercises fresh output names, byte verification, duplicate copies, conflicting IDs, missing entries, private dependencies, parent cycles, changed stories, escaped text, protected paths, job reservations and validation of a page export. The second checks the distributable files, local links, guide sections, headers, example reader, pinned project list and design catalog. These checks do not fetch external links, establish historical truth or decide who may read a story.

## Rehearse the human steps

- **Start.** Extract the ZIP into a clean folder. Disconnect. Open `Open me.html` in a browser. Try the six diagrams and check that each opens its own design. Follow the three large resource links to the project account, AI brief and field guide. Open a chapter, search for a word, follow a form link, copy a prompt and return. Use keyboard alone, then a narrow display.
- **Album log.** Enter an invented note and correction. Export and reopen. Check that the original words remain and the new note is attributed. Try a file from the wrong tool and keep the previous log intact.
- **Page Catcher.** Keep the four practice views out of order, including the reverse. Save and check the sorted JPEGs, filenames, cue list and reading brief. Try fast turning, repeated sides, a small change on a steady page and a moving camera. Compare with a human count. Never conclude every page is present just because the scan stopped.
- **Listening room.** Try the sample transcript, then a short approved local test recording. Seek to a cue, set the end, replay the selection, save and reopen the notes. Check the original clock. The practice cues have no real audio.
- **Reader.** Follow a citation and a parent link in [the invented example](examples/reader.html). Hide a linked source in a disposable demo workspace and rebuild with a new name. Check page source as well as the visible page. Write a withheld name into an otherwise cleared story to see why a human still has to read it.
- **Optional media commands.** Use a short test movie, [export stills](tools/README.md#recover-stills), compare frames and inspect hashes. Run [printed text recognition](tools/README.md#draft-a-reading-of-printed-pages) on the unpacked practice pages if Tesseract is installed. Look for lost punctuation, cut lines and stray marks.
- **Print.** Print the visit card at fit-to-page. Check that someone can read it in a dim room, write on it and find the question they need.

## What the first edition was tested against

The release checks used invented family text, generated notebook pages, test video, short audio and timed cues. They included importing and exporting notes, reloading corrections, comparing saved frame selections with the movie and blocking a changed source file. The handbook was opened offline in a Chromium browser at widths from 320 to 1366 pixels. This is a starting point for testing on other devices. A narrow browser is only a simulation of a phone.

The printed-page test used Tesseract with English language data. The transcript in the teaching story is invented. No speech model’s accuracy on a particular family voice or handwriting model’s accuracy on a real notebook is implied. Compare a sample with the original first.

Local links are checked by the suite. Some external repositories restrict automated checks or require a person to sign in. Paid collections are listed for evaluation only. No subscription or paid search is needed to use the kit.

## Working on the guide

The Markdown, CSVs and SVGs are the source material for `Open me.html`. The last file is already built. To regenerate it after editing these documents, use a separate development environment with `markdown-it-py==3.0.0` installed, review all inputs and run `python3 tools/build_guide.py`. Add `--check` to check for drift instead of writing. The local reader can be rebuilt from `python3 tools/family.py demo ../Practice`. Review any differences by hand. The print editions are separate, shorter field references to review alongside a text change.

The project survey compares documented workflows at the revisions listed in [github-projects.csv](research/github-projects.csv). It does not certify those projects, remote service policies or paid access. The 60 design entries are ideas. Twelve have illustrations and the fictional reader is an interactive example.

## Limits worth keeping beside the tools

The toolkit does not identify faces, generate missing testimony, infer parents, determine legal rights, maintain a live shared tree, encrypt a reader, provide an automated backup service or host a private website. The browser tools need local file and download support. Browser media support depends on the device. Test on the actual phone and laptop before relying on it on a visit. There is always a paper route.
