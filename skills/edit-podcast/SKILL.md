---
name: edit-podcast
description: Edit conversational podcasts in their original language, refine pauses and disfluencies, prepare highlight intros, collect per-edit and reorder decisions, or update chapters against a user-designated final audio file. Use for reversible audio editing and listening review, not standalone copyediting or visual clip design. Assess transcription and language-review capability per recording.
---

# Podcast Editing & Review

Make a conversation easier to follow while preserving meaning, speaker differences, and natural delivery. Understand the content before setting editing targets. Report technical checks separately from listening judgments. Follow the user's scope and established choices; these defaults do not authorize unrelated changes or publication.

## Establish the task and language context

Read the nearest project instructions, designated audio, existing edit records, and show notes. The user's chosen version takes precedence over filenames, modification dates, and previous “final” versions. Record file identity, hash, measured duration, channels, and sample rate.

Identify the recording language(s), accents or dialects where relevant, the preferred collaboration/review language, and the requested show-notes language. Infer these from clear context; ask only where ambiguity affects the work. Preserve original-language content and code-switching. For a new language, mixed-language material, or uncertain transcription, read [language-aware editing](references/languages.md) before proposing cuts.

| Request | Action | Read as needed |
|---|---|---|
| Understand an episode / plan edits | Cover the full content; explain proposed omissions and joins | [Content and collaboration](references/workflow.md) |
| Remove distracting fillers / shorten pauses / repair an awkward edit | Judge function in context, prepare comparison clips, revise locally | [Fluency](references/fluency.md), [language checks](references/languages.md) |
| Select opening highlights | Offer candidates and a recommendation; confirm the number, selections, and order with the user before final assembly | [Content and collaboration](references/workflow.md) |
| Review edits and reordering | Expose every change with before/after context and individual decisions | [Review workflow](references/review.md) |
| Update timestamps only | Locate chapters in the designated final audio; preserve wording and grouping | [Final timestamps](references/timestamps.md) |
| Explain what happened at a timestamp | Bind the feedback to the listened-to version; inspect original audio and actual edit records | [Content and collaboration](references/workflow.md) |

## Editing principles

- Preserve concrete stories, necessary qualifiers, counterexamples, disagreement, and uncertainty. Do not reduce a conversation to conclusions alone.
- Track content deletion, pause compression, word-level cleanup, reordering, and intro assembly separately. Shortening silence does not mean fillers were removed.
- Filler lists identify candidates, never automatic deletions. Consider semantic function, local repetition, complete sound boundaries, and whether the result improves the passage. Do not transfer a Chinese word list or a single timing threshold to another language.
- A long gap can contain breath, quiet speech, or responses. Evaluate the whole hesitation and shorten only suitable portions. Keep, partially shorten, remove one repetition, change the join, or reverse a local edit as appropriate.
- ASR word times, low-energy points, zero crossings, and fades are not evidence of complete words or natural delivery. Check the neighboring sounds and the combined result of nearby edits.
- A reported problem calls for a local explanation and repair, plus a check of the same failure mechanism elsewhere. It does not justify undoing every edit.
- Preserve source audio and historical versions. A user's manually edited version becomes the content authority; do not accidentally restore stories they already removed.
- Do not claim to have listened or approved naturalness when evidence consists only of text, waveforms, alignment, or decoding. Identify the unreviewed parts and provide precise audition links.

## Execution and cooperation

For substantial changes, briefly state the working version, scope, protected material, and completion evidence. Continue within existing authorization. Do not turn every export into another approval request.

1. **Content coverage.** Read the full available transcript and check important audio. If coverage is missing, obtain it before claiming full understanding; flag unclear language, speakers, or names.
2. **Candidates and a trial.** Preserve context, function, rationale, and risk. Use a small representative set to compare editing strengths before expanding. For an unfamiliar recording language, first establish a reliable transcription and review route.
3. **Traceable execution.** Record source sample ranges, output positions, parent versions, protected passages, and stable change IDs. Merge overlapping cuts without double-counting; recheck nearby edits together. See [tool contracts](references/contracts.md). Reordering requires a segment sequence, not a deletion-only map.
4. **Individual review.** Use [the review page](references/review-page.md) to show every edit and reorder, including surrounding material and actual rendered audio where available. Offer keep this change, restore original, adjust partly, and discuss. Choices record feedback; they do not directly edit audio. Unmarked items remain unreviewed.
5. **Feedback and delivery.** Map the user's timestamp to the correct audio, explain what changed, and revise locally. Deliver the requested audio, review access, recoverable records, and matching chapter times. Clearly separate completed checks from pending listening judgments.

For highlight intros, confirm the proposed count, chosen excerpts, and order with the user; there is no fixed number. Reuse an existing explicit choice without asking again. While awaiting a necessary choice, prepare candidate auditions and continue independent body edits, but do not finalize the intro.

Stop when authorized work is complete, known semantic and technical issues are addressed, and remaining uncertainty is actionable. Do not withhold a usable review version merely because full human listening is pending; do not label an export as published.

## Tools and current coverage

Reuse the project's working editor and transcription tools. Check local FFmpeg/ffprobe; waveform matching also needs NumPy/SciPy. The skill does not bundle a universal transcription model. Confirm suitability for the recording language and audio conditions. Remote transcription uploads require authorization.

Included helpers:

- `scripts/build_review.py`: generate a portable page for individual decisions, notes, local drafts, and feedback export/import.
- `scripts/make_review_demo.py`: create clearly labelled synthetic examples and tones for interface verification.
- `scripts/timeline.py`: validate sample-level cuts, protections, and recoverable mappings.
- `scripts/align_chapters.py`: propose waveform-based chapter locations, exposing repeated matches and disagreement.
- `scripts/update_shownotes.py`: replace only reviewed times after verifying audio identity, duration, and unchanged chapter text.

The bundled review interface supports English and Simplified Chinese. Generate it with `--language en` or `--language zh-CN` to match the preferred review language; reuse the existing explicit choice. This localizes interface labels and messages only, preserving transcript content and feedback identity. For other interface languages, agree on a supported interface or adapt and test it. Unicode content support does not establish full RTL layout or verified audio quality in every language.

The [lessons](references/lessons.md) come from a Chinese-language episode. Use their decision principles, not their word lists, counts, durations, or language-specific assumptions as universal rules.
