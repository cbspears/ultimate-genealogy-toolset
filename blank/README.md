# The five tables

[Home](../README.md) · [Worked case](../examples/case.md) · [Filling the tables](../tools/README.md) · [Reading evidence](../guides/04-evidence.md)

Copy these headers into a new private folder outside this kit. You can use a text editor or import them as UTF-8, comma-separated text. Keep every column as plain text so a date, ID or expression is never silently changed. Start with `private` for sharing. The local reader includes only explicitly cleared rows subject to other checks.

| File | One row describes | Notes |
|---|---|---|
| [people.csv](people.csv) | A person | P0001 is a permanent key. A display name can be partial. Keep earlier names and alternate spellings |
| [sources.csv](sources.csv) | An item actually seen or heard | S0001 identifies the item, with creator or teller, kind, collection, page or time and permitted local file. Record access level and related copies in private notes |
| [claims.csv](claims.csv) | A statement about one person relying on one source | C0001 connects P0001 to S0001 with a locator, words where available, confidence and reason. Use a second row for a second source |
| [relationships.csv](relationships.csv) | A supported tie between two people | R0001 runs from one ID to another. For parent roles the parent goes first. Record a specific source, location and your reason |
| [stories.csv](stories.csv) | One reviewed story per person, optional | A title, space-separated claim IDs, sharing flag and SHA-256 of the exact file `stories/P0001.md`. Read the story again after any change |

Use at least four digits after the capital letter, starting above zero. Assign each number once. Source, claim and person IDs are independent. The numbers above illustrate the pattern. Only the coordinator chooses real IDs.

## A tiny rehearsal

With the first two tables in place, try this fictional claim row in a **separate practice copy**. The quotation marks around text containing commas are CSV delimiters.

```csv
claim_id,person_id,claim,event_date,place,source_id,page_or_time,exact_words,confidence,sharing,reason
C0001,P0001,The caption on the back of print 4 names Fox Bend and September 1956.,,Fox Bend,S0001,"Back, line 1",Our last Sunday at Fox Bend. Sept. 1956.,Confirmed,private,Only the inscription is confirmed.
```

The source should point to the supplied inscription. The uncertain date of exposure belongs in a question. To see all five tables populated with invented examples and an offline reader, [run the demo](../tools/README.md).
