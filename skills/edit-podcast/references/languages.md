# Language-aware editing

Use this reference for a new recording language, multilingual conversation, uncertain transcription, or a request to translate editorial material. The workflow can transfer across languages; an individual edit still needs evidence from that recording.

## Keep three language choices separate

- **Recording language(s):** preserve what each speaker actually says, including code-switching, dialect, quoted speech, and names.
- **Collaboration/review language:** use the user's preferred language for explanations. Keep the original wording alongside any translated explanation so the edit can be checked against audio.
- **Show-notes language:** follow the requested output language. Translation requires its own scope; a timestamp-only update must leave all existing wording, scripts, punctuation, and grouping unchanged.

Do not ask a redundant language questionnaire. Use existing context; clarify a missing choice only if it changes the work. A request for multilingual product introductions does not authorize dubbing, translated audio, or rewriting the episode.

## Establish a reliable path before a full pass

Inspect the available transcription and editing tools. Check actual output on a representative excerpt containing the language mix, names, quieter speech, overlap, hesitations, and transitions found in the episode. Model labels and advertised language coverage do not establish suitability.

Compare transcript and audio for omissions, false repetition, translations replacing original words, and language-switch failures. Word alignment is a separate capability: useful transcription does not prove reliable word boundaries. If the necessary language understanding or listening capability is unavailable, flag the affected ranges, request transcript corrections or a fluent reviewer's judgment, and continue work that does not rely on the uncertain interpretation. Do not make destructive semantic cuts based only on guessed meaning.

## Judge function before deleting words

Words commonly called fillers can also introduce a reformulation, signal a stance, express uncertainty, hold a turn, or acknowledge another speaker. Examples such as Chinese “就是／我觉得” and English “like／you know／I mean” are candidate cues, not deletion lists. Repetition may be emphasis or interaction rather than a mistake.

Use the speaker's local delivery and the function of the utterance to choose pause length. Do not assume one language or culture has a uniform speaking rhythm. When estimating candidate density, use meaningful utterances and timestamps rather than assuming whitespace-separated words; transcripts in different scripts can tokenize differently.

Check complete sound boundaries, neighboring phonemes, inflections, breath, and intonation. A written word boundary is not necessarily a safe audio cut. Do not infer correct pronunciation or naturalness from a cleaned transcript. For code-switching and dialect passages, preserve unclear material and flag it rather than replacing it with a more familiar expression.

## Preserve text during review and delivery

Keep transcript excerpts in Unicode and in the original language. Do not normalize spelling, case, diacritics, punctuation, or script just to simplify timestamp matching. Maintain speaker and language annotations when needed; distinguish original speech, corrected transcription, translated explanations, and editorial suggestions.

For right-to-left scripts, verify the rendered original text, punctuation, mixed Latin names, and timecodes in the chosen review interface. The bundled interface offers English and Simplified Chinese labels, selected at page generation with `--language en` or `--language zh-CN`. It has no complete RTL layout. Adapt and test an appropriate interface when required; do not claim full RTL support from successful JSON or text encoding alone.

## Report evidence at the right level

Separate file/timeline integrity, transcription adequacy, semantic review, boundary review, and fluent listening. The current real editing lessons are from a Chinese-language episode; other languages require real-recording trials. Unicode regression tests establish preservation of text, not transcription quality, cultural fit, or listener experience.
