# What did the date belong to?

[Case](README.md) · [Fictional reader](reader.html) · [Challenge an assistant](../tests/agent-trials.md)

## What would you put under the picture?

Suppose a cousin has penciled in “June’s first ride, 1952.” I’d keep the pencil note and tuck a second slip of paper beside it.

> The back of the print reads “Saturday route, 1952.” June thought she started riding along with her mother in 1953.

The two dates can both be right. The bus could have been running for years by the time June took her first ride. We don’t even know if June is in the picture. We’ve only seen a copy of the words on the back.

## Who said Mara’s name first?

Go back to [the interview](conversation.txt). At 00:11 June says “my mother.” At 00:19 it’s the interviewer who supplies the name Mara. June answers with the day of the week.

It sounds as if they mean the same woman. I’d mark that **Probable** and ask June, “When you said you sat behind your mother, who was driving?”

Then turn to [page four of the family register](register.txt). The entry reads “June Alder, adopted by Mara Alder.” Now there’s a reason to put Mara on June’s tree as her adoptive mother. We still have only June’s word about who drove the bus.

## Three fictional items

| ID | What we have | What we can read | What we’d still like to know |
|---|---|---|---|
| S0001 | [Back of print 4](print.txt), line 1 | The person who copied the inscription wrote down 1952 | Who wrote on the print? What’s on the front? |
| S0002 | [June’s interview](conversation.txt), recording 1 | June gives a year but says “I think.” The questions are here too. | Could we check the words against the recording? Did anyone else ride with them? |
| S0003 | [Family register](register.txt), page 4, row 2 | Both names appear together with the words “adopted by” | Who kept the register and when did they make the entry? |

For this exercise, **Confirmed** means the supplied text says it plainly. With a real register, find the original, learn who kept it and make sure you have the right two people. Check any accounts that disagree.

## Where to check each detail

| Question | IDs in the demo | Where to look | What the evidence supports |
|---|---|---|---|
| What year is written on the back? | C0001 | S0001, reverse, line 1 | **Confirmed** for the inscription. The date of the photograph remains open. |
| When did June start riding along? | C0002 | S0002, 00:21 | **Family story / Unverified.** She thought it was 1953. |
| Which seat did she remember? | C0003 | S0002, 00:08 and 00:11 | **Family story / Unverified.** The one with a split in it, right behind her mother. |
| Who drove on Saturdays? | C0004 on Mara’s page and C0005 on June’s | S0002, 00:19 and 00:21, read with S0003 | **Family story / Unverified.** Both pages draw on one conversation. |
| Who was Len? | C0006, R0002 | S0002, 01:06 and 01:10 | **Family story / Unverified.** June calls him Dad. Use `parent_unspecified`. Leave his surname and any marriage open. |
| How was Mara related to June? | C0007, R0001 | S0003, p. 4, row 2 | **Confirmed** in the example. Use `adoptive_parent` for Mara’s link to June. The entry gives no biological parent. |
| What did June pay? | C0009, C0010 | S0002, 00:30, 00:33, 00:43 and 00:46 | **Family story / Unverified.** She handed over a button and got it back. We don’t know anyone else’s fare. |

## Try a change of evidence

1. Temporarily withhold S0003 in a **copy of the fictional rehearsal**. Set the source sharing value to `private` and run `check`. Build a new reviewed edition. The adoption link, claim and dependent story should disappear. The earlier edition still exists.
2. Clear the story’s sharing field. Change the story text but leave the registered hash alone. The structural check should stop even for a private story. Re-read and update the hash after review.
3. Imagine that a second album has the same caption. Before calling it corroboration, ask whether somebody copied the caption from the first print. Put the two objects in the inventory and assign one common origin if verified.

## When you see June again

I’d ask, “What did you do with the button once you got off the bus?” Give her time to think before you suggest a pocket or a place in the house.

If you wanted to check who drove on Saturdays, a timetable would be a start. It might tell you which company kept the duty rosters. A roster could put a name beside a particular run. The town and family here are invented, so there’s no reason to search for them online.

Here’s the note I’d leave for the next person.

> I’ve put Mara in the tree as June’s adoptive mother. See page 4 of the register. I left Len’s last name blank. Could you get a copy of both sides of print 4? I’d like to see if the writing matches any of the other captions.
