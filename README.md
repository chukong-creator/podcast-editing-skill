# Podcast Editing & Review

**English** · [简体中文](README.zh-CN.md)

**Make your podcast easier to listen to. See, hear, and revisit every edit.**

After recording a conversation, the difficult work is deciding what to keep. Is a passage adding something, or repeating a point? How much of a pause can you shorten? Does a cut preserve the speaker's meaning and delivery? And when you make another edit yourself, how do the chapter timestamps catch up?

This Codex skill helps you plan edits, refine pacing, review individual changes, and update chapters against the final audio. AI handles the preparation, change tracking, and mechanical checks, while you focus on **editorial decisions and how the conversation sounds**.

Built for independent hosts, interview and conversation podcasts, and small production teams. Start with a raw recording or bring an existing edit. The workflow is designed to work across recording languages, with transcription and listening quality assessed for each episode.

**Get started:** [Install in Codex](#install-in-codex), add your episode files to a project, and ask:

> Use $edit-podcast to understand this recording and propose edits. After making the agreed changes, give me a review page where I can compare the original and edited audio and decide whether to keep each change.

## Where it helps

| When you're stuck on… | How it helps | What you get |
|---|---|---|
| A long recording with no clear editing plan | Maps the conversation, identifies repetition and essential context, and explains proposed cuts | An edit plan with locations, reasons, and proposed joins |
| Fillers and pauses that slow the conversation down | Distinguishes meaningful speech from redundant hesitation and tries different editing strengths | Comparison clips and a separately saved review version |
| An edit that sounds awkward | Traces your timestamp to the right version, source passage, and nearby edits | An explanation, a local revision, and before/after playback |
| Moving a passage without losing the thread | Shows the original and proposed order, plus the joins at both locations | A reorder you can accept, adjust, or reverse |
| Choosing highlights for the opening | Suggests excerpts, a count, an order, and an estimated intro length for you to confirm | Highlight candidates and an intro preview with its transition into the episode |
| Chapter times that no longer match your final cut | Locates chapters in your designated final audio while preserving the existing copy | Updated timestamps tied to the version you intend to use |

## Review every change

The review page lists each content cut, pause adjustment, filler edit, reorder, and intro change. Search by content or ID, filter by change type, or return to items you haven't decided on yet.

Each item shows **what changed, where it was and where it is now, and why the change was proposed**. Compare the original passage in context with the actual edited audio, then record your decision:

| Your decision | What it means |
|---|---|
| Keep this change | Accept the edit as shown |
| Restore original / Restore original order | Undo this edit or return the passage to its original position |
| Adjust partly | Specify what to preserve or change in a note |
| Discuss | Leave a question open for another pass |

![Review an individual edit: compare the original and edited passage, listen, and record a decision.](docs/images/review-decisions.en.png)

For a reorder, compare the original and new sequence, the entry and exit at the new location, and the join left behind at the original location.

<details>
<summary>See the reorder review page</summary>

![Reorder review with original and new sequences, three audition points, and individual decisions.](docs/images/review-order.en.png)

</details>

*These are screenshots of the working review page using labelled synthetic examples. The sample text and tones are not a real episode.*

Your decisions are saved as drafts in the current browser. When you're ready, **export the feedback file and return it to Codex** for the next edit. Marking an item does not immediately change the audio. Undecided items stay unreviewed, and you can import an exported file to continue later.

## What you contribute

### 1. Bring the files and define this pass

Provide the audio and identify the version to work from. Include any transcript, brief, previous edit records, or show notes you already have. Point out passages that must stay.

Indicate the recording language or language mix, your preferred language for feedback, and the language you want for show notes. Existing context is reused, so you don't have to answer the same questions every time.

You can ask for an editing plan, filler cleanup, a few repaired joins, or timestamp updates only. You don't need to restart the whole process or prepare technical manifests yourself.

### 2. Make the editorial choices that matter

AI prepares concrete proposals and audition material. You decide which expressions to preserve, what pace suits the show, and whether significant cuts or reorders work.

**You confirm the number, selection, and order of opening highlights.** There is no fixed count, and you can choose an opening without highlights. Choices you've already made are carried forward.

### 3. Listen and give a location-specific response

Use the review page or tell Codex directly:

> The transition at 5:11 in this version sounds abrupt. Check what changed there, try preserving the full breath, and inspect similar joins.

You don't need to diagnose a technical setting first. AI locates the change, explains it, and makes a local revision while retaining other decisions you've confirmed. For playback, the review page asks you to select the source and edited audio files on your computer.

Listen to the delivered version and identify the file you consider final. Chapter times are then checked against that file.

## What you receive

Deliverables depend on the scope of your request:

| Deliverable | Why it matters |
|---|---|
| Edit plan and change notes | Understand what changed, why, and what was preserved |
| A separate review audio file and per-change review page | Compare versions and decide on individual changes |
| Feedback and recoverable edit records | Revisit a passage without losing other confirmed work |
| Chapters aligned to the delivered audio | Keep existing show notes useful as the episode changes |

If you make another cut yourself, designate it as the new working version and continue from there.

## Try it on a real excerpt

For a first session, choose an excerpt with speaker handoffs, pauses, and restarts. Ask for a trial edit and a review page. Compare the result with the original, give feedback on the editing strength, and then decide how to approach the full episode.

> Use $edit-podcast to trial-edit this excerpt while preserving natural delivery. Show each change with original and edited playback, and let me keep it, restore the original, or request a partial adjustment.

Already finished editing? Start with a smaller task:

> Use $edit-podcast to update the chapter timestamps for my final audio. Keep all chapter titles, grouping, and other wording unchanged.

## Working across languages

The editorial workflow, version tracking, individual decisions, and chapter checks can be used with different recording languages. Transcription accuracy and listening quality depend on the language, accent, recording conditions, and available tools. Start with representative material when working in a new language.

- **Keep the recording in its original language.** An English introduction to this skill does not imply translation of speech or transcripts. Preserve code-switching and quoted passages.
- **Judge fillers and pauses in context.** Expressions such as English “like” or Chinese “就是” are cues to investigate, not automatic deletion rules.
- **Choose review and show-notes languages separately.** Keep original wording available for comparison. Translation is a separate request; timestamp-only updates preserve the existing text.

The real editing lessons so far come from a Chinese-language episode. Full-episode results in English and other languages still need validation with real recordings. Text-preservation checks establish that characters survive processing; they do not prove transcription quality or natural delivery.

**The review page is available in English and Simplified Chinese.** Ask Codex to use your preferred interface language when generating the page. This changes the controls and status messages, not the transcript or recorded content. Other interface translations and a complete right-to-left layout are not implemented.

## Before you begin

This is a **skill for Codex**, including editorial guidance, a review page, and supporting tools. Transcription, audio editing, and export depend on the tools available in your local environment. Codex checks those prerequisites; initial setup may require installing dependencies.

You provide the final listening judgment. The workflow was developed through a real Chinese-language podcast project; chapter updates were checked against that episode, and the review interface has been functionally tested. See [validation records](VALIDATION.md#language-coverage) for the scope of that evidence.

The review page reads selected audio locally. Uploading recordings to a remote transcription service requires separate authorization, as does publishing an episode. This repository is maintained as private and contains no original recordings, full episode transcripts, or credentials.

## Install in Codex

With access to the repository, download it and ask Codex:

> Install skills/edit-podcast from this repository into my Codex skills directory. If a version is already installed, compare it first and preserve my local changes.

The previous skill name was `edit-chinese-podcast`. When upgrading, compare and back up the old directory, install `edit-podcast`, and then move the old skill out of the active skills directory so only one set of rules is active. Keep your audio and review records.

Open a new session and invoke `$edit-podcast`. You can also ask Codex to generate a synthetic review demo before using real episode material.

<details>
<summary>Manual installation, demo generation, and development</summary>

Copy the entire `skills/edit-podcast` directory to `${CODEX_HOME:-$HOME/.codex}/skills/`. Compare and back up an existing installation before replacing it.

Generate a synthetic demo from the repository root, using a fresh output directory:

```sh
python3 skills/edit-podcast/scripts/make_review_demo.py /path/to/new-demo-folder --language en
```

Open the generated `review.html` and select the two WAV files from the same folder in the page's audio controls. You can then audition clips and record decisions. Use `--language zh-CN` for the Chinese demo. For actual episode manifests, `build_review.py` accepts the same language option; the underlying content and feedback identity remain unchanged.

Audio alignment needs FFmpeg/ffprobe; waveform scripts also need NumPy/SciPy. Transcription and audio editing tools are selected for the actual environment and language. The review-page generator uses the Python standard library only.

For development checks, use an isolated environment:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest discover -s tests -v
```

- [Skill entry point](skills/edit-podcast/SKILL.md)
- [Language-aware editing](skills/edit-podcast/references/languages.md)
- [Review workflow — Chinese](skills/edit-podcast/references/review.md)
- [Review-page data and feedback format — Chinese](skills/edit-podcast/references/review-page.md)
- [Audio and timeline tools — Chinese](skills/edit-podcast/references/contracts.md)
- [Review record template — Chinese](skills/edit-podcast/assets/review-record.md)

The repository is the maintained source; the installed skill is a working copy. Validate updates before syncing them. Keep episode audio, full transcripts, and review feedback in the episode project rather than committing them here. The page collects decisions; audio changes happen in the subsequent editing step.

</details>
