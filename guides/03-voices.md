# Save the whole voice

[Home](../README.md) · [Listening room](../field/listening-room.html) · [Album log](../field/album-log.html) · [Next, judge the evidence](04-evidence.md)

The minute somebody tells you a funny story is the minute you’ll want to send around. Keep the minute before it. Someone may have asked, “Was that your brother or your uncle?” And keep the minute after it. That can be when the teller says, “Wait, I got that part backward.”

## At the table

Ask about recording, transcription and sharing separately. Make a ten-second test and listen back. Give every file its own short code. Say it aloud with the date, the people who agree to be named and the item you’re looking at. Record the names of the people in the room, including anyone off microphone, in a private note. Say when the subject or speaker changes. Don’t correct every name as you go.

Use the phone’s own recorder. If the screen locks, check the test file before trusting a long interview. Turn off interruptions where practical. Having somebody else enter [album notes](../field/album-log.html) frees you to listen. You can also jot down `2 / 14:20 / back porch` on paper and put it in order later. Give the speaker a way to withdraw or restrict a passage.

## On the first evening

1. Preserve the untouched files and make a second verified copy. Number them in recording order. File 2 starts at zero again. Device filenames and modified dates are weak evidence of conversational order.
2. Listen to the ends. Check whether the last words of one part fit the first words of the next. Log missing stretches and overlaps. Measure the files before estimating how much has been transcribed.
3. Keep an inherited transcript as a separate source artifact. Check the first and last sentences against each recording, then sample the middle. Mark **heard**, **draft only**, **partly covered**, **missing** or **unplayable** for each time range. A long text file can still miss a whole conversation.
4. Give the most important five minutes a careful listen before transcribing hours. Try the accent, the distant voice and the part with two people talking. A summary can make the point of a story sound more certain than the speaker did.

## An optional local transcription route

Use a transcription tool you’re allowed to run. Many work on your computer after the software and model are downloaded. Check the language and whether any data leaves the device. To work entirely by ear, jump to the next section.

For example, if you already have the [OpenAI Whisper command line](https://github.com/openai/whisper) and [FFmpeg](https://ffmpeg.org/ffmpeg.html) installed, try a short authorized working copy in a **new private directory**. First use can download a model. Make sure the output directory is new. Model names, time and memory needs vary. These commands use local programs, separate from this kit.

```sh
ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "interview.wav"
ffmpeg -nostdin -n -i "interview.wav" -t 120 -vn -map_metadata -1 "trial.wav"
whisper "trial.wav" --model small --task transcribe --output_format vtt --output_dir trial-draft
```

For timing at individual words, [faster-whisper](https://github.com/SYSTRAN/faster-whisper) is another option. Keep model, version, language, segmentation settings and whether silence was filtered. If a file contains two separate microphones, check both channels before mixing them. A model can miss a person, invent text over quiet sound or turn an unfamiliar place into a familiar one. See the [Whisper model card](https://github.com/openai/whisper/blob/main/model-card.md). Timing and speaker labels need checking.

A clip that starts 600 seconds into a recording and contains a sentence at 18.4 seconds points to **618.4 seconds in the original**, assuming no time was removed inside the clip. If you removed pauses, spliced pieces or changed speed, keep a mapping per segment. Don’t add one offset to the entire edit.

## Make a passage findable

Open **field/listening-room.html** locally. Load the original audio and, if you have one, a UTF-8 SRT or VTT transcript for that same file. Search for a distinctive word. Try the words on either side if the name was misheard. Click a sentence, listen, rewind, slow it down, and press **Use** to take its draft into the form. With audio alone, mark **Start here** and **End here**.

Use the recording code and label the speaker. Leave a question mark if two voices are hard to distinguish. A useful note says “possible school name at 02:17, check the annual,” even if you never get the word. Select the appropriate review state, add the limit on use, and keep the passage. **Save notes** downloads a JSON copy with timings. Reopen it with the same audio and check it. Preserve both revisions if you correct it later.

For each chapter, record the source ID, start and end on that file, speakers, what happened, people and places mentioned, questions, transcript status and permission. [Cue sheet](../forms/cues.csv) · [Edit log](../forms/edits.csv).

| Weak label | A label somebody might open |
|---|---|
| Recording 1, part 2 | The bedroom over the kitchen |
| Childhood | The day Dad took Ruth out of school |
| Relationships | Which house did Grandpa Walt mean? |

These are exercises from [Ruth’s fictional interview](../examples/README.md). No audio of those people exists.

## Edit for a listener

Let a short excerpt begin with enough of the question to make the answer intelligible. Keep the repetition if the second time is where the teller’s meaning comes through. Never make someone answer a different question. If you cut an aside or join nonadjacent phrases, label the excerpt as edited, retain an edit log, and give authorized listeners a link to the original passage. Keep recording time distinct from the excerpt’s duration.

A good family page has a title, a sentence identifying the people, a way to listen, a readable transcript, the original time and a way to offer a correction. The full interview may have a smaller audience than one cleared passage. Before releasing anything, play the exported audio all the way through. Check both edges for a remark that was meant to remain private.
