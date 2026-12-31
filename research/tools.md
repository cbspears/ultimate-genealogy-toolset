# Choose a tool for one job

[Directory](README.md) · [30 GitHub project reviews](github-guides.md) · [Local commands](../tools/README.md) · [Design gallery](../guides/07-design.md)

Start with a phone, a pencil and a way to make a second copy. Most of these tools can wait until something is slowing you down. The external projects below are options to evaluate. The kit runs without installing them, apart from the specifically marked command-line tasks. Check the documentation, license, data destination, version and export options before using a real archive.

## Choose a small setup

| Situation | First setup | Add something when… |
|---|---|---|
| A first visit | Phone camera and recorder, [visit card](../print/visit-card.pdf), private folder | Pictures start getting mixed up. Use [Album log](../field/album-log.html) |
| A notebook on loan | Phone stand, clear test image, [Page Catcher](../field/page-catcher.html), [literal reading prompt](../guides/02-pages.md) | Pages are mostly typed. Try OCR on a few pages and compare the errors |
| Family interviews | Original audio, [Listening room](../field/listening-room.html), corrections and timing log | You have hours to transcribe. Try a local speech model on five difficult minutes |
| A growing archive | [Tables](../blank/), [forms](../forms/README.md), a copy in a different location | Repeated joins and manual corrections cost more than a small database |
| An existing tree | Original export, a local viewer, one tested link | You need to store conflicting evidence, manage many sources or preserve multiple parent connections |
| Relatives want to read it | [Offline reader](../examples/reader.html), a printed page, a time to read it together | You can maintain an authenticated site and a private contribution queue |

## Capture and transcription

- **Photographs.** [digiKam](https://www.digikam.org/) for local cataloging, [ExifTool](https://exiftool.org/) for inspecting metadata and [Pillow](https://github.com/python-pillow/Pillow) for repeatable working copies. Keep the unmodified file and its original context. Check orientation, location fields, camera notes and embedded thumbnails on anything you plan to show.
- **Sound and film.** [Audacity](https://www.audacityteam.org/) for listening and making a cut, [Kdenlive](https://kdenlive.org/) for video, [FFprobe](https://ffmpeg.org/ffprobe.html) for file information and [FFmpeg](https://ffmpeg.org/ffmpeg.html) for repeatable exports and frame selection. Log each cut against the full recording. [Worked audio commands](../guides/03-voices.md)
- **Speech.** [Whisper](https://github.com/openai/whisper), [faster-whisper](https://github.com/SYSTRAN/faster-whisper) and [whisper.cpp](https://github.com/ggml-org/whisper.cpp) offer different setup and hardware choices. Try the same segment with a proper name, interruption and silence. Listen for invented words and omitted replies. Local programs may need to download weights before they work offline.
- **Print and handwriting.** [Tesseract](https://github.com/tesseract-ocr/tesseract) is a starting point for printed pages with a suitable language model. Try [Transkribus](https://www.transkribus.org/) for handwriting only after checking service terms, costs, language and permission to transfer images. A multimodal assistant can propose readings with a page reference. Compare the result with the page, especially numbers, ditto marks and crossed-out lines.
- **Books.** [PyMuPDF](https://github.com/pymupdf/PyMuPDF) for page images and extracting text already present. [PDF.js](https://github.com/mozilla/pdf.js) for an in-browser reading interface. Map digital page, printed page and physical leaf separately. A PDF text layer can disagree with the print.

## Bind the evidence to the family

- **Plain notes.** A text editor, Markdown or [Obsidian](https://obsidian.md/) can keep one note per question. Review plugins and sync settings. Export only approved extracts from a larger notebook. [Zotero](https://www.zotero.org/) can hold bibliography and edition details. Add exact images and page numbers yourself.
- **Tree software.** Try [Gramps](https://github.com/gramps-project/gramps) for a desktop project. For a shared, managed tree compare [Gramps Web](https://github.com/gramps-project/gramps-web), [webtrees](https://github.com/fisharebest/webtrees) and [GeneWeb](https://github.com/geneweb/geneweb). Decide who can edit, who reviews and who maintains updates and backups. Use invented data to test a viewer’s access.
- **Interchange.** Check [GEDCOM 7](https://gedcom.io/specifications/FamilySearchGEDCOMv7.html) and its [specification repository](https://github.com/FamilySearch/GEDCOM) against what your programs actually export. [GEDCOM X](https://github.com/FamilySearch/gedcomx) is a separate data model. Inspect a sample before assuming two tools exchange the same fields.
- **Tidy and query.** [OpenRefine](https://github.com/OpenRefine/OpenRefine) can group similar labels for human review. Use it on a copy. [SQLite](https://github.com/sqlite/sqlite) suits a local relational register. [DuckDB](https://github.com/duckdb/duckdb) can interrogate large sets of tables. Normalize a search column while preserving original text. Never use clustering as an automatic person merge.

## A drawing that answers a question

| Want to show | Projects to examine | Prototype before committing |
|---|---|---|
| Tree from an export | [Topola](https://github.com/PeWu/topola) and [Topola Viewer](https://github.com/PeWu/topola-viewer) | Load an invented file, move the center and compare two parent roles. Verify where the data goes |
| Family relationships | [family-chart](https://github.com/donatso/family-chart), [dTree](https://github.com/ErikGartner/dTree), [D3 hierarchy](https://github.com/d3/d3-hierarchy) | Try multiple partners, shared ancestors, an unknown parent and a child with several parents. A tree layout can need repeated appearances of one ID |
| Journeys and places | [Leaflet](https://github.com/Leaflet/Leaflet), [MapLibre GL JS](https://github.com/maplibre/maplibre-gl-js), [D3 geo](https://github.com/d3/d3-geo) | Try a town that changes jurisdiction and two places with the same name. Preserve a list view and uncertainty |
| Patterns in dates | [Observable Plot](https://github.com/observablehq/plot), [Apache ECharts](https://github.com/apache/echarts) | Plot dated appearances first. Keep unknown years out of numeric averages and show the missing count |
| Flows and communities | [D3 Sankey](https://github.com/d3/d3-sankey) and [Gephi](https://github.com/gephi/gephi) | Label whether counts mean people, events or families. A network of witnesses or neighbors can suggest a search without proving kinship |
| A curated family book | [Found](https://github.com/0xBreadguy/found) and [family-book](https://github.com/tymrtn/family-book) | Make one feature story with a return to the original, a place and a correction path. Read the repo’s current directions before importing anything |

Web maps can send a provider the area you’re viewing. Review map, geocoding, tile and attribution terms separately. For example, see [OpenStreetMap attribution](https://www.openstreetmap.org/copyright) and its [tile policy](https://operations.osmfoundation.org/policies/tiles/). Use authorized local data for a private offline edition. The [design catalog](designs.csv) is independent of any particular library.

## If you build a site

A static file can be enough. For a larger custom project, [esbuild](https://github.com/evanw/esbuild) can bundle code and [Playwright](https://github.com/microsoft/playwright) can rehearse navigation, direct links, keyboard controls and different screen sizes with fictional data. For hosted deployments, first read [the private site checklist](../guides/11-site.md). Keep the domain, access controls, code, published edition, backup and original research as separate decisions.

## Try a round trip before you migrate

1. Make an **invented** test household with two identical display names, an accented name, two different parent roles, an uncertain year, a source image, a page reference, a private fact and an unresolved link.
2. Export a copy. Open it in the proposed tool in a blank workspace. Inspect each person, role, date expression, original spelling, note, citation, link, image and audience.
3. Export again. Reopen in a new workspace. Compare the same fields plus the number of unique people, links and source references. Note if IDs changed, private fields appeared, attachments vanished or distinct roles collapsed.
4. Keep a mapping from earlier to later IDs. Preserve the original program’s native backup, the interchange file, the media, the comparison and the software versions. Resolve every loss that matters before adopting the new copy.

A program can draw an impressive tree while losing the sentence that explained why you doubted one of its links. Check that sentence first.
