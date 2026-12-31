# Let the agents carry the paperwork

[Home](../README.md) · [One-file brief](../START-HERE.md) · [Next, prompts you can reuse](09-prompts.md)

You don’t need multiple agents. One assistant can do the following jobs in sequence. The important separation is between a guess, a reading and a decision.

## How to run a session

**Begin by asking for one reading.** Give the assistant one authorized item and a question. Wait to see whether it can find the page or hear the recording. If it can only see text pasted into the conversation, that’s what it should cite.

**Make a small first return.** Require one caption, its exact locator, something that could be wrong and one next question. Check the result personally. If it makes up a place, time, identifier or quote, narrow the task and correct the instruction before giving it a whole box.

**Choose a role by the work.** A text model can organize notes. A vision-capable model can attempt handwriting. A speech model can suggest time-aligned words. A script is usually better at checking that every ID exists and every copy has the same bytes. A familiar family voice can settle the pronunciation of a name better than any of them.

**Set a budget.** For a first round try one relative, two record series, one town, a short time window and no paid access. If you are billed by page, audio duration, tokens or worker time, record the limit before launching. Try one representative page and five difficult minutes before estimating the whole job. A bigger model won’t fix a missing page.

## When you have permission to split the work

| Role | Reads | Returns | Cannot decide alone |
|---|---|---|---|
| Coordinator | Last handoff, registers, permissions, open jobs | Bounded tasks, final IDs, decisions and a new handoff | Whether private material can be shared |
| Interviewer | One approved memory or album | Teller, words, time, family vocabulary and the question that came next | Whether a family term is a legal or genetic link |
| Reader A | Full page and surrounding entries | Literal transcript with doubts and line numbers | Which person it must be |
| Reader B | Same material without A’s reading or preferred theory | Independent reading and comparison letters | Whether a repeated transcription makes a second witness |
| Archive researcher | One question, jurisdiction, years, permitted collections | Record, locator, limits and negative search log | Whether a hit earns a permanent link |
| Skeptical reviewer | Returns and underlying copies | Best rival, missing evidence and the weakest supported step | Whether to remove competing accounts |
| Editor | Cleared claims, voice and images | A scene or caption with claim IDs and corrections | What to publish or who may see it |
| Archivist | Inventory, checked paths and authorized backups | Missing originals, duplicate bytes and restore results | Whether a duplicate is safe to delete |

Use roles in the order the question needs. Two agents running the same surname search tend to bring back the same tree. One looking for probate and one looking for land can come back with different witnesses. Two readers looking at one page are a check on legibility. They still have one source.

## A job small enough to finish

```text
Job           route-01
Question      Does the supplied note say date of exposure, date of trip or neither?
Input         The practice item “Print 4, reverse” and its attached transcription only
Rival         A caption added years later by someone else
Limit         One item, no internet, one reading, no money
Return        Exact words, locator, what the date might mean, one thing to inspect
Stop          If there is no image, say so and limit conclusions to the transcript
Write         Job folder only, no changes to master data
```

[Reserve a job](../tools/README.md#reserve-one-job) on one computer, or use the [activity sheet](../forms/index.csv) in a shared private workspace. A reservation is a claim on a task. It doesn’t mean a worker is running.

### The exchange that survives a lost chat

1. Keep a **current** pointer to the latest approved registers and an **inbox** for new proposals, separate from those registers. Give both a date, revision and owner. Keep private materials out of status notes.
2. Give each job a unique ID, source edition, output folder and stop rule. When working across drives, designate one writer to allocate jobs. A local file lock cannot coordinate disconnected copies.
3. Record a start when someone actually takes the job. During long sessions append a brief progress note at agreed intervals or on a material change. Record paused, blocked, complete and superseded states. Never rely on a chat message as the only copy.
4. Require a [return](../forms/return.md). Treat every new report as a lead. Check its source and page, grade, evidence of access, provenance and whether another worker already used the same witness. Keep file IDs and content digests so renamed copies don’t become new discoveries.
5. Only the coordinator assigns permanent IDs and writes a reviewed edition. Maintain a mapping from temporary IDs. Keep competing versions. A question that requires the owner’s judgment goes to [waiting](../forms/waiting.csv).
6. Test that the next worker can resume using the [handoff](../forms/NEXT.md) alone. After a crash, inspect existing output and running work before retrying any state-changing step.

## Use a second pass that can disagree

On a transcription, withhold the first reader’s proposed name. On an identity question, give the reviewer the alternatives and ask what each predicts. On a family story, have a cold reader explain who was speaking after two sentences. On an archive audit, check files against citations in both directions.

Questions worth asking a model before accepting its answer:

- Which page did you actually see? What came only from a snippet?
- Which two sources might be copying each other?
- What detail would make these two candidates impossible to merge?
- What would you have expected to find if the opposite answer were true?
- What in this paragraph came from you rather than the speaker?
- If I removed the weakest parent link, which conclusions would disappear?

## Different AI products, same work

A chat assistant can read [one document](../START-HERE.md) and return proposed rows. A coding assistant such as Codex or Claude Code can also work with local files and run the checks if it has permission. A separate search assistant can return candidate records without receiving permission to write the reader. For a system supporting portable skills, inspect [the skill](../skills/family-history/SKILL.md) before choosing how to make it available. Never assume that working on a local folder keeps a model’s input on that machine.

A new assistant knows only what it can actually access. Share only the **question and evidence** it needs. Keep logins, home directories and private chats out of the exchange.
