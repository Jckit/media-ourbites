# Preparing a spoken edit

Use the approved research packet and the episode's copywriting skill when available. Start with one question, the tempting wrong explanation, the evidence that displaces it and the concrete consequence for the viewer. Keep uncertainty, date, scope and units audible. Compare three first lines with their first images. Trim any explanation the action already conveys without removing a material qualification.

## Sam and the Creative Director

Sam supplies the question, promised answer, boundaries and sources in `writing`. Keep stable scene IDs, a role, a concrete job, a picture cue and the intended read in the existing scene copy. For a longer piece identify what each chapter discovers and what that makes us ask next. Flag any claim that must stay qualified in speech.

The Director maps those intentions to [narrative building blocks](../skills/ourbites-creative-director/references/narrative-building-blocks.md) in the same episode. Check the planned beats in the marked read together. A visual change must preserve the causal claim and reveal timing. If a cut changes what the words mean, return the exact scene, lost meaning and proposed line to Sam. Update affected cues and recheck adjacent beats when copy changes. Use `--require-narrative` on the existing preparation command at director handoff. Early copy drafts can run without direction.

## From script to audition

Use the [fictional offer](../examples/copy-coffee.json) to learn the episode fields. Each sentence has one spoken stress, a short performance direction, the pause after it in milliseconds and a picture response in the scene. The last pause is zero. Keep directions outside the spoken text. Stress suggests delivery. The [Creative Director](../skills/ourbites-creative-director/SKILL.md#direct-captions-with-the-picture) decides whether the picture needs typographic emphasis.

Run from the repository root with a fresh ignored output folder.

```sh
python scripts/prepare_copy.py examples/copy-coffee.json --out out/coffee-read
python scripts/generate_lead_voice.py --dry-run --sectioned --text-file out/coffee-read/narration.txt --output out/coffee.wav
```

The first command prepares a clean script, marked read, local HTML and delivery JSON. The dry run plans sections without synthesis. Use continuous reads for connected thoughts. The existing preset remains unchanged. Sectioned recording is optional. Listen through joins in context and try one connected take first when the speaker changes character.

For authorised local auditions, reuse matching sections using `--takes` with the copy compiler. Match exact text and settings. Keep original takes, local voice configuration, models, reference text, generation receipts and all audio out of version control. The [sample editor](../scripts/assemble_voice_edits.py) validates selected file hashes and records offsets. Human listening and permission precede a final narration lock.

## Word timing and picture

With a local faster-whisper installation use `python scripts/align_voice_captions.py --audio out/read.wav --output out/clock.json`. Check the draft word boundaries against the selected mix including the last syllable. Correct text and line IDs against the actual delivery. Follow [caption direction](REEL-CAPTIONS.md) and [editable picture handoff](FILMCRAFT-EDIT.md). Recheck timings whenever the read, playback speed or pauses change.
