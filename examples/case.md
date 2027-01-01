# Was it a dollar or $485?

[The story](README.md) · [Family album](reader.html) · [Try the exercise with an AI](../tests/agent-trials.md)

## What did Grandpa Walt mean?

In this fictional interview, Ruth’s son remembers his grandfather saying it cost a dollar to move a house. He asks, “Is that the house Grandpa Walt said they moved for a dollar?” Even he isn’t sure Walt meant this one.

Read [Ruth’s reply](conversation.txt) at 00:52. She thinks the dollar bought the house back. I’d keep the words “I think” in any version I sent around the family.

[Dunn & Sons’ bill](receipt.txt) lists a $485 charge for hauling a frame dwelling from Fox Bend to Mill Hill and setting it on a foundation. The owner supplied the foundation. The bill specifically excludes the porch.

Bill 184 tells us what the movers charged Ada. It can’t tell us which house Walt had in mind or whether Ada had to buy hers back. For that second question I’d look for the agreement that let her take the building away.

## A caption I’d put in the album

> Fox Bend, September 1956, according to the writing on the back. Ruth remembered seeing the house on the road by the feed mill. Years later her son slept in her old bedroom on Mill Hill.

I’d leave the date of the move off the caption. The photograph has a month written on it, the bill has a date, and Ruth remembers being taken out of school. None of those gives us the day the house went up the road.

## Four items to check

| Item | What to look at | What’s missing |
|---|---|---|
| S0001 · [Back of print 4](print.txt) | “Our last Sunday at Fox Bend. Sept. 1956.” | Who wrote that? When did they write it? |
| S0002 · [Ruth and her son](conversation.txt) | What Ruth saw, what her son remembers Walt telling him, and what Ruth thinks the dollar bought | We have a transcript. We can’t hear Walt speak, and there’s no audio of the interview. |
| S0003 · [Family register](register.txt) | Page 4 names Ruth and Ada together and says “adopted by.” | Who kept the register? Is there a dated entry elsewhere? |
| S0005 · [Mover’s receipt](receipt.txt) | The name of the customer, both places, the work, the price and the signature | No parcel number, buyback price or exact moving day |

S0004 is a withheld practice item. It plays no part in the story. The line numbers for the bill start at the company name. In these exercises, **Confirmed** means the text says it plainly. With real papers, check the originals, the people they identify, who kept them and any evidence that disagrees.

## What goes on the tree?

The register says “Ruth Larkin, adopted by Ada Larkin.” That gives us an adoptive mother. Ruth’s son says “Grandpa Walt” and Ruth answers “Dad told you that?” That’s good reason to record what they called him. There’s no surname for Walt here and no entry saying whether he married Ada or how he became Ruth’s father.

| Question | Entries | Where to look | Reading |
|---|---|---|---|
| What did the caption say? | C0001 | S0001, back, line 1 | **Confirmed** for the inscription only |
| Which place is this? | C0002 | S0002, 00:04 and 00:08 | **Family story / Unverified.** Ruth agrees with her son’s identification. |
| What went under the water? | C0003 | S0002, 00:13 and 00:18 | **Family story / Unverified.** Ruth says the cellar is down there. |
| Who slept upstairs? | C0005 | S0002, 00:23 and 00:26 | **Family story / Unverified.** Ruth connects her room at Fox Bend with the one her son slept in on Mill Hill. |
| Who was Walt? | C0006, R0002 | S0002, 00:48 and 00:52 | **Family story / Unverified.** Use `parent_unspecified`. |
| Who was Ada? | C0007, R0001 | S0003, page 4, row 2 | **Confirmed** in the example. Use `adoptive_parent`. |
| Did Ruth see the move? | C0009 | S0002, 00:34 and 00:37 | **Family story / Unverified.** The stop at the feed mill comes from Ruth. |
| Who remembered the dollar? | C0010, C0011 | S0002, 00:48 and 00:52 | **Family story / Unverified.** Keep the two explanations separate. |
| What did the movers charge? | C0004 on Ada’s page, C0012 on Ruth’s | S0005, lines 2–8 | **Confirmed** for the $485 charge. Both pages quote one bill. |
| Was it this very house? | C0013 | S0005, lines 3–5, compared with the interview and register | **Probable.** The customer and both places match. We can’t rule out a second dwelling. |

## What I’d look for next

When a reservoir project acquires a farm, there may be a file for the land and a separate agreement for removing a building. I’d look for the tract file, a signed release or a receipt for the house itself. I’d also look for a photograph on Mill Hill and ask Ruth to point to her bedroom window in both pictures. The people and places here are fictional, so keep the exercise offline.

## Try changing the evidence

In a [fresh practice copy](../tools/README.md), set S0005 to `private` and run `check`. Build a new reviewed edition. The bill and the story that relies on it should disappear. Ruth’s account of the feed mill should still be there. The earlier edition stays as it was.

Now try withholding S0003. The adoptive link should disappear too. Read the remaining text yourself for names or details a relative might want withheld.
