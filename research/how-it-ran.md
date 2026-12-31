# How I ran a family history project with AI

[Start](../README.md) · [One file for an assistant](../START-HERE.md) · [Source directory](sources.md) · [Software options](tools.md)

The first thing I would do again is put a photograph in front of someone and let them talk. The first thing I would do sooner is write down who had the photograph, which side they were looking at and the exact place in the recording where they started laughing.

## Did I build the tree first?

I worked back and forth between the tree and the material people had kept. An interview gave me names, work, places and questions. An older family history told me which connections someone had already looked for. A chart made the gaps visible. Then I’d go back to the interview with a better idea of what to listen for.

I’d save a person’s place in the family as soon as I could describe it honestly. Some people had enough for a chapter. Some had a name, a relationship and a photograph somebody could help identify. A person didn’t have to be a direct ancestor to be worth a page.

The part that saved the most work was giving each person one permanent ID. A profile, a marker on a map and a name in a story could all open the same person. I didn’t have to write a separate web page from scratch for each new relative. I still had to decide what was worth saying about them.

## What I kept behind the pages

| Working material | What it did for the project | A small version you can use |
|---|---|---|
| An inventory and original files | Kept every page, photograph, letter and recording connected to the person who supplied it | [Item register](../forms/items.csv) and a private originals folder |
| A numbered source register | Let a reader get back to a specific page, image or time | [Sources](../blank/sources.csv) and a full permitted copy |
| A people file and separate family connections | Made the same people usable in a book, family chart, map and search | [People](../blank/people.csv) and [relationships](../blank/relationships.csv) |
| Conflicts, searches and waiting lists | Kept unanswered questions alive and stopped repeated searches of the wrong volume | [Decisions](../forms/decisions.csv), [searches](../forms/searches.csv) and [waiting](../forms/waiting.csv) |
| Dated research notes and an activity index | Let another assistant resume at the last image read, even after a long conversation ended | [Session handoff](../forms/NEXT.md) and [index](../forms/index.csv) |
| An edition for readers | Gave relatives finished pages and a way to point out a mistake | [Fictional example](../examples/reader.html) and [correction register](../forms/corrections.csv) |

These tables are a small, portable version of the method. You can keep an existing tree in its native software. Start with a handful of IDs that point back to it.

## Where the machines earned their keep

**Turn one item into several kinds of work.** Give a reader a whole chapter. Ask for names and spellings, relationships actually stated, time and place, an anecdote worth hearing in full and an unresolved question. Require a page or time for each. Then inspect the original around every important line.

**Separate the jobs.** I used different assistants to look in different places, transcribe the same hard passage independently, and challenge a proposed answer. The person looking for a record didn’t need permission to change the website. I kept a list of who had each question, what they had actually returned and when. A supervisor had to reopen the source. A stalled task was still unfinished.

**Let the computer find omissions.** Compare every source with its saved file. Then reverse the comparison. Which files are absent from the register? Which conversations stop halfway through? Which people exist in one chart but have no usable page? A file can be safely backed up and still have contributed nothing to the story.

**Make the writer earn the opening sentence.** I learned to give a draft to someone who hadn’t just read the research and ask who the people were and what was happening. If they couldn’t tell, the story needed another sentence near the top. A quotation with the original voice attached can do more than a paragraph of praise.

## Which tools went where?

I used a combination of AI readers and coding assistants, including Codex, Claude and Grok, with separate research assignments and a written handoff. I drew on [a genealogy research skill](https://github.com/sliday/genealogy-research) and used [Found](https://github.com/0xBreadguy/found) for a curated reading edition. A small custom site gave me room to combine the views the family liked. The [comparison of 30 projects](github-guides.md) includes other approaches worth borrowing. You can do the first session with one ordinary chat.

The research archive and the reading site had different jobs. I kept working copies, dated deliveries and verified backups across local storage, a network drive and Google Drive, with a decision about what could go to each. For the website I used Vercel and a custom domain. I built the pages from a reviewed selection. A relative opening a page didn’t need access to the home drive. Changing an original meant checking and rebuilding the affected edition.

If you’re setting up your own version, first try the [local reader](../tools/README.md). For hosting, read [the access and release checklist](../guides/11-site.md). Keep the underlying archive out of the deployment. A new domain or repository alone provides no family access policy.

## What I would do this weekend

1. **Visit.** Take one picture, ask permission and record ten minutes. If a book comes out, film a few pages and check the words before tackling the rest.
2. **That evening.** Make two checked copies. Write one caption and split out three statements with sources. Leave one question for someone who was there.
3. **Tomorrow.** Ask the assistant to check the hardest statement against one permitted collection. Read the page it returns. If you only get an index hit, keep the image on the waiting list.
4. **Bring it back.** Let the teller hear or read it before you show anyone else. Ask what you missed. Put the answer with the story.

The archive will grow. A good first edition can fit on a single sheet of paper.
