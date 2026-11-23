# Podcast Editing & Review

**English** · [简体中文](README.zh-CN.md)

Give Codex a recording or a cut you've already made, and tell it what you want to work on. You can compare two ways to arrange a conversation, hear a trial mix, or update chapter times after a final export. Follow each change back to the audio and decide what to keep, restore, or adjust.

## Start with the version you have

| What you want to do | What you'll get |
|---|---|
| **Decide what to cut from a long conversation** | A timed map of the episode and proposed edits, with the context and tradeoffs for major cuts. Listen to a proposed reorder in context before using it across the episode. |
| **Fix dragging passages or awkward joins** | Before-and-after excerpts so you can judge restarts, pauses, and handoffs between speakers. |
| **Continue from your own edit** | Work based on the file you choose. When earlier chapters, protected passages, or decisions matter, Codex checks where they belong in the new cut. |
| **Make an intro, add music, or balance voices** | Highlight candidates and comparison clips. You choose what goes in the intro. For a mix, get matched listening excerpts and measured loudness and peaks from the export. |
| **Fix chapters after the last export** | Chapter times checked against your final audio, with your existing titles, groups, and copy preserved. |

## Tell Codex what you'd tell an editor

Put your audio in the project and point to the version to use. If you already have a transcript, passages you want to keep, or show notes, add them too. Try one of these requests.

> Use $edit-podcast on this recording. Show me where you'd cut and what each major cut would lose. If you'd move a segment, make a short comparison I can listen to first.

> Use $edit-podcast with my manual cut. Keep the conversation as it is, suggest intro highlights, and give me a mix comparison that includes a quiet voice and a transition into music.

> Use $edit-podcast to check this final audio and update only the chapter times in my show notes.

## Listen and decide what stays

Start with the comparisons that need your judgment, then open the full review list whenever you want to examine an edit. See the reason and the time in each version. Hear the before and after, including the old and new joins when a section moves.

Choose **Keep this change**, **Restore original**, **Adjust partly**, or **Discuss**. Save decisions as you listen and export them back to Codex for the next revision. You can also give feedback in your own words, such as “At 5:11 in this file, the reply comes in too fast. Can you bring back the breath?”

![Review page showing before-and-after comparisons and decisions](docs/images/review-decisions.en.png)

<details>
<summary>See a reorder comparison</summary>

![Reorder review showing the original and revised order with audition controls](docs/images/review-order.en.png)

</details>

The screenshots show a working review page with synthetic examples and tones. For an episode, choose your local audio files in the page. The page records decisions for Codex to apply in a new export.

## Install in Codex

If you have access to this repository, download it and ask Codex:

> Install the skills/edit-podcast folder from this repository in my Codex. If I already have it, compare and preserve any local changes first.

Open a new session and invoke `$edit-podcast`. The earlier directory was named `edit-chinese-podcast`. When upgrading, back up that directory and move it out of the active skills directory.

This is a Codex skill. Transcription, editing, and export depend on the audio tools available for your project. The recording keeps its original language, and the review controls are available in English and Simplified Chinese. The real cases so far use Chinese recordings. For a new language or accent, start with a representative excerpt. File checks and measured levels help you review the work. Your listening determines whether an edit fits your show. [Validation record](VALIDATION.md)

<details>
<summary>Manual setup, demo, and development</summary>

Copy `skills/edit-podcast` into your Codex user skills directory, usually `~/.codex/skills/`. Compare and back up an existing copy first.

Create the synthetic demo in a new output directory from the repository root.

```sh
python3 skills/edit-podcast/scripts/make_review_demo.py /path/to/new-demo-folder --language en
```

Open `review.html` and select the two WAV files in the demo folder. Use `--language zh-CN` for the Simplified Chinese demo.

Audio analysis uses FFmpeg/ffprobe. Waveform tools also use NumPy and SciPy. The review-page generator needs only the Python standard library. Run the development tests from the repository root.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest discover -s tests -v
```

[Skill entry point](skills/edit-podcast/SKILL.md) · [Music and dialogue levels](skills/edit-podcast/references/post-production.md) · [Review-page format](skills/edit-podcast/references/review-page.md)

Keep episode recordings, full transcripts, and review feedback in the show's own project.

</details>
