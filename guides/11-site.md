# Family pages that can take a correction

[Home](../README.md) · [Design choices](07-design.md) · [How to build the offline reader](../tools/README.md) · [Privacy](../PRIVACY.md)

Imagine a cousin opens a page at breakfast. She recognizes the bus driver. “That was her Sunday coat. I’ve got another picture of her in it.” How many steps does it take to tell you that? What will you have to look up later to understand which coat she meant?

Design for both ends of that exchange.

## The cheapest useful edition

Open the [fictional reader](../examples/reader.html) after unzipping. Try a name, a family link and a citation. A single HTML file is enough for a reading session on one laptop. You can sit beside someone and use the [album log](../field/album-log.html) to collect their corrections. The included reader is local and read-only. There is no hosting bill or online inbox to maintain.

For a wider family edition, agree on the audience first. A file you send can be copied onward. An online edition can change quickly when someone withdraws permission but a downloaded copy cannot be recalled reliably. Some pages are best read together once.

## A front door that works for cousins

**Say who made it and why.** Play a short, cleared recording on request. Offer the same words as text. Introduce people before quoting them. A cousin should not need a family dictionary to understand the first paragraph.

**Offer a few real starting points.** Find a name, hear a story, open a map. If you rotate previews, keep the navigation still, let people pause and choose any card, stop when they interact and honor reduced motion. Keep every destination in an ordinary list. [W3C carousel guidance](https://www.w3.org/WAI/tutorials/carousels/)

**For anyone unsure, offer three optional questions.**

| Ask | Use the answer |
|---|---|
| Who or which side do you know? | Start from that profile or household. Include “I’m not sure” and let the reader change it. |
| Would you rather listen, read, follow a branch or visit a place? | Suggest one actual page with a sentence about why you chose it. |
| A couple of minutes or no hurry? | Open a caption or short cue for the first. Offer the complete account or source trail for the second. |

Remember the route back. You can keep preferences in the open tab. Never require a reader to declare a relationship just to browse.

## A page needs an address

Give each person, event, story, place, record, page and clip a stable internal ID. Use opaque links in a protected edition. These invented examples illustrate the contract for a custom reader.

| Link | What a relative should see |
|---|---|
| `#person/P0001` | Who this is, connection to a chosen reader, one story and the records behind it |
| `#story/T0001` | What happened, when and where if known, who told it and what remains uncertain |
| `#audio/A0001?t=33` | A stopped player at the original cue and a highlighted transcript passage |
| `#book/B0001/page/4?line=2` | The right side of the right page, a readable line and a way to inspect adjacent pages |
| `#place/L0001` | The right place and era, nearby family events, zoom, pan, reset and a text list |
| `#item/I0001/back` | The reverse of the photograph with the inscription and the person who read it |

When a place has a confident match, link it in the sentence as well as in a sidebar. Index historic spellings and accents. If a word could mean several towns or a person’s surname, offer a choice or leave it plain. Avoid turning every occurrence inside a quotation into a distracting link.

On a name, offer a preview with the person’s preferred name, approximate era, family path and one detail. Make it work with tap and keyboard focus. Keep a direct profile link. Use text as well as line style to mark uncertainty. Preserve zoom, selected person and scroll position on return. A pinned header should leave the target heading visible. [W3C accessible media tutorials](https://www.w3.org/WAI/media/av/)

## Let the reader point to the exact thing

Put **Add a memory or correction** on the profile, photograph, story and individual passage. Open a small panel beside the item. Keep the place in the book or recording.

1. Automatically include the item ID, version, side or timestamp and a short visible preview. Let them correct the target.
2. Ask for a display name. Offer an optional match from profiles the person may already see. Include “none of these.” A selected name is a self-description. It conveys no new access.
3. Ask “What do you remember?” Accept a typed note, correction or attachment. Ask who witnessed it and what may be quoted or shared. Allow a private response to the editor.
4. On success show a receipt, explain who will see it and keep the current page. Preserve the draft locally in the form if upload fails. Make cancel and retry clear.
5. Put it in a private review queue. Compare with the original, keep the prior reading, record the decision in [corrections.csv](../forms/corrections.csv) and generate a new edition only after approval.

Separate “I recognize myself” from “I am authorized to edit this record.” A private submission should never instantly become a family fact.

## How the parts fit together

```text
Private archive and decisions
    → explicit list of permitted fields and media for this audience
    → reviewed edition with its own version, index and copies of approved files
    → protected reader
                 ↓
        separate submission inbox → human review → proposed changes
```

The family website can serve a frozen edition while originals stay on a home drive, a network storage device or an approved backup. A new file there will reach the site only if you explicitly build a new edition or connect a live data source. Favor a repeatable export. Review the exact pages, search data, thumbnails, audio, source labels and downloads that will be served.

**One possible hosted setup.** Keep application code separately. Deploy the reader to a provider such as Vercel. Require authentication before delivering any private content. Store approved media in private object storage, authorize reads on the server and keep submissions separately. Review [deployment protection](https://vercel.com/docs/deployment-protection), [password protection and plan limits](https://vercel.com/docs/deployment-protection/methods-to-protect-deployments/password-protection) and [private object storage](https://vercel.com/docs/vercel-blob/private-storage). Check deployment previews, production and custom domains independently. A private source repository alone does not establish who can visit a deployed site. [GitHub Pages overview](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)

A shared password can be forwarded. For different audiences, use individual access, allow only explicitly approved actions on each request and provide a way to revoke one person. Avoid names in logs and public previews. Keep secrets out of client code and Git. Use authenticated routes even for media ranges. For uploads, enforce size and format limits, inspect content, assign new storage names and isolate files pending review. See the [OWASP access guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) and [upload checklist](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html).

## Rehearse a release with invented people

- **First visit.** Hand someone a phone. Can they find the driver, hear or read a short passage, return from the map and leave a correction without coaching?
- **Wrong audience.** Sign out. Try a bookmarked page, search response, source index, old edition, preview, direct image, audio segment and download. Use two test readers with different permissions. Check that the narrower reader cannot see protected names or relationship counts.
- **Withdrawing a passage.** Remove the permission, rebuild and check the excerpt, transcript, subtitles, captions, search suggestions and cached pages. Record what copies might still exist.
- **A failed contribution.** Try an oversized file and a second click on submit. A private test note should stay out of the published feed and an accidental retry should not create two assertions.
- **A way back.** Keep the previous approved edition, document the rollback and rehearse restoring it only if its permissions still hold.

If this sounds like too much to maintain, host a family reading night. Sit down with one page and ask someone to bring the next one.
