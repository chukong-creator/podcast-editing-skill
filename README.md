# Edit your podcast with Codex

**English** · [简体中文](README.zh-CN.md)

Give Codex a podcast recording or a cut you've already made, and tell it what you want to change. With `edit-podcast`, you can try a single edit, mix a finished conversation, or fix the chapters after your last export. **Hear the original and the edit side by side before deciding what stays.**

## What can it do for me?

| Where you are | What you'll get |
|---|---|
| **I recorded a long conversation. Where should I cut?** | A timed map of the conversation and suggested cuts, with an explanation of what each major cut would remove and how the surrounding parts fit together. |
| **The content is there, but some parts drag or feel rushed.** | Before-and-after clips so you can judge restarts, pauses, and handoffs between speakers. |
| **I've already made my own cut. Can we start there?** | Edits based on the file you choose. Codex locates earlier chapters, passages to keep, and changes you've already reviewed when they matter to the new cut. |
| **The conversation is ready. I need an intro, music, or more even voices.** | Intro candidates and mix comparisons. You choose the excerpts and their order, and can check measured loudness and peaks in the export. |
| **I've exported the final audio. My show notes are out of sync.** | Chapter times you can paste back into your existing show notes, with the titles, groups, and copy preserved. |

## Listen to one edit before changing the whole episode

Start with the edits that need your judgment. In the review page, you can see why each edit was made, find it in both versions, and hear the clips. When a section moves, you can hear how it starts and ends at the new position and what the old position sounds like without it.

Choose **Keep this change**, **Restore original**, **Adjust partly**, or **Discuss**. You can leave a note such as “Give her a little more room before the reply.” Export your decisions back to Codex to guide the next revision.

![Review page showing the original and edited excerpts, the reason for the edit, and decision controls](docs/images/review-decisions.en.png)

<details>
<summary>See how to review a reorder</summary>

![Reorder review showing the old and new sequence and three joins to listen to](docs/images/review-order.en.png)

</details>

The screenshots use synthetic examples. For your own episode, choose your audio files in the review page. The page reads the files locally and records your decisions about the edits.

## How do I start?

Copy this request into Codex. After installation, open a new session and invoke `$edit-podcast`.

> Install skills/edit-podcast from https://github.com/chukong-creator/podcast-editing-skill. If I already have the skill, compare the two copies and preserve any local changes.

For your first pass, put a short recording in your project. Tell Codex which file to use, what you want to keep, and what to work on.

> Use $edit-podcast to try editing just the first three minutes. Keep the breaths and laughs between speakers. Give me the original and one edited version so I can hear how it feels.

You can also start with one job on a finished episode.

> Use $edit-podcast with this final MP3 and update only the chapter times in my show notes.

<details>
<summary>Try the review page without using your own audio</summary>

From the repository root, generate an English demo with synthetic audio.

```sh
python3 skills/edit-podcast/scripts/make_review_demo.py ./review-demo --language en
```

Open `review.html` in the new folder and select `original.wav` and `edited.wav`. Use `--language zh-CN` for the Simplified Chinese interface. Use a new output folder for each run.

</details>

## What do I need?

This is a Codex skill. Transcription, editing, and export depend on the audio tools available to your project. The audio stays in its original language. The review interface is available in English and Simplified Chinese. The workflow is informed by two real Chinese-language episodes. For a new language or accent, start with a representative excerpt. [Validation record](VALIDATION.md)

<details>
<summary>Manual setup and development</summary>

Copy `skills/edit-podcast` into your Codex user skills directory, usually `~/.codex/skills/`. Compare and back up an existing copy first.

The review demo uses only the Python standard library. Audio analysis uses FFmpeg and ffprobe. Waveform alignment also uses NumPy and SciPy.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest discover -s tests -v
```

[Skill entry point](skills/edit-podcast/SKILL.md) · [Music and dialogue levels](skills/edit-podcast/references/post-production.md) · [Review-page format](skills/edit-podcast/references/review-page.md)

</details>
