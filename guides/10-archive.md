# Can you still find the original?

[Home](../README.md) · [Local tools](../tools/README.md) · [Private family site](11-site.md)

Suppose someone spots the wrong sister in a picture. You want to find the uncropped print, turn it over, hear who first identified her and discover where you used that caption. Now imagine the link to the print has expired and the person who scanned it has moved. What do you wish you had saved?

## A ten-minute start

1. Make one private folder **outside** this kit. Add an `originals` folder and a `review` folder. Put a copy of the item in the first and your notes in the second. Leave the item on the device it came from until you have checked the copies.
2. In [items.csv](../forms/items.csv) record its old name, new location, who supplied it, occasion, order and what it came with. Give the front and back separate item IDs and a common origin ID. Photograph the envelope or album page too, if allowed.
3. Write down what you can do with it in [permission.csv](../forms/permission.csv). The subject, the photographer, the person who owns the album and the person telling the story may all be different.
4. Open a copy from a second place. Can you read the smallest date? Hear the last words? Identify the owner and permitted audience without asking anyone?

If paper is deteriorating, see the [National Archives family storage guide](https://www.archives.gov/preservation/family-archives/storing) and [digitizing advice](https://www.archives.gov/preservation/family-archives/digitizing). Avoid bending a binding or peeling a photograph to hurry the job.

## How much should you keep?

| What you used | Save when you have permission | Preserve the way back |
|---|---|---|
| Household in a census | Full cited sheet with its headings, facing or continuation sheets used, then any crops | Year, place as enumerated, district, sheet, side, dwelling or row, collection and image |
| Parish entry | Full register page, any key, margin, heading, prior year or adjacent page relied on | Parish, denomination, volume, entry number, event type, image and written page number |
| Newspaper notice | Full legible page and issue identification. Keep the complete issue if consulted as a whole | Masthead, edition, town, issue date, printed page, column, headline and archive identifier |
| Book, reel, packet or diary | Complete permitted item when you used the whole work. Otherwise keep the cited pages, surrounding material used, title and identifying pages | Author or creator, title, version, publication details, repository, series, reel or item, image and page |
| Website or public database | Allowed download or page capture, exact text relied on, stable catalog entry and access date | Distinguish an index from the document. Keep a route from the collection’s home page. Avoid temporary links with access keys |
| Recording | Original, timing map, transcript versions, edit list, selections and use decisions | Original file ID and clock for each word used, even in a much shorter clip |
| Restricted or mixed personal material | Only the permitted passage or a locator. Keep unrelated material with its owner | Describe what was actually seen, who controls the original, how to return and the restriction |

A clipped name can hide a heading that changes its meaning. Record what appears above the row. Keep the item you actually used alongside any better copy you later obtain. A snapshot can preserve material after a link breaks. Access to a page alone tells you little about whether you can redistribute it.

## A filing system that survives changing software

```text
MyArchive/
  originals/roll-1/    verified copies, never edited
  inventory/           capture receipts with paths, byte counts and SHA-256
  work/                one folder per question or reading
  review/              access, permissions, gaps, decisions, transcription review
  stories/             dated drafts elsewhere, current text by person ID here
  editions/            frozen files prepared for one particular audience
  people.csv           names and stable IDs
  sources.csv          what you actually inspected
  claims.csv           statements with precise locators
  relationships.csv    directed links, uncertainty and reasons
  stories.csv          optional register of checked versions
  NEXT.md              permission limits and the next unfinished question
```

If a person’s name changes, update the display name and keep the old spelling. If a person was mistakenly combined with someone else, log the split and reassign each claim after inspection. Keep an explanation for retired IDs. A file hash tells you whether two copies contain the same bytes. Two different hashes can still represent one letter.

## Audit in both directions

**From each statement back.** Can you find the quoted words on the cited page? Did you see the image or only an index? Is a local file legible, complete and allowed? Check a sample of the *published edition*, including hidden drawers, search results, audio, maps, image descriptions and downloads. An ID in a table cannot guarantee it works in a page.

**From every incoming item forward.** For each file find the source, what was extracted, what is still unread and why anything was excluded. An interview needs a list of time ranges, a book needs a page list and a photograph needs its reverse. Mark blanks, repeats, missing sides and illegible sections. A folder full of transcripts can still conceal an hour of unheard sound.

[Run the local audit](../tools/README.md) and keep [a coverage sheet](../forms/coverage.csv) for what requires a person. Choose the three missing originals most likely to change a relationship, correct a story or disappear. For each, give the best copy in hand, exactly what is missing and a permitted way to inspect it. Keep access barriers on the [waiting list](../forms/waiting.csv). Do not buy or request anything just to fill the sheet.

## Back up the decisions, too

Aim for a working copy, another independent copy on separate storage and a permitted copy in a different location. Keep a version offline or protected from accidental deletion. Protect sensitive copies and keep access recovery information separately with an agreed custodian. Read the [Library of Congress suggestions for digital photographs](https://blogs.loc.gov/thesignal/2011/10/four-easy-tips-for-preserving-your-digital-photographs/).

When using a local disk, network storage and a cloud folder, define which items may travel to each. A private diary can stay in one collection while an approved passage goes in a family edition. A shared folder can faithfully repeat a mistake. Keep dated copies that cannot all be changed by the same sync action.

1. Before copying, confirm the correct disk or network share is connected. Check the destination identity and audience. Look at the latest [release receipts](../forms/releases.csv).
2. Compare path, object ID, version, length and hash. Copy new permitted items only. Preserve both sides of a conflict. Never infer consent to delete from a missing entry.
3. Read the saved bytes back from each destination. Compare hashes on the actual downloaded file. Record an exception for a converted cloud document and compare its contents separately.
4. Restore one small complete story into a fresh folder. Disconnect from the network. Open the original, transcript, citations, reader and permissions. Replace a broken link and document the repair in a new edition.

Do this after a large intake and before handing over custody. Give a second person a chance to try with only the written instructions. Their first question usually tells you what the archive still needs.
