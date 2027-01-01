# Directed reel captions

The creative director owns the type treatment and the relationship between each phrase and the picture. The editor owns the measured clock. Keep all private clocks, renders, reference reels and audio under ignored local paths.

1. Run `python scripts/build_captions.py out/episodes/ID/captions/clock.json` with the measured words, including line IDs. The first run creates `caption-direction.json` beside the clock. It starts with neutral captions. `suggestions` lists spoken emphasis cues for the Creative Director to consider or ignore. Only `accents` changes the styling.
2. Listen through the full read. Mark the phrase that earns attention in each shot. Use reference edits for phrase rhythm, movement and timing. Keep the Ourbites lettering from styles/captions.json throughout. Preserve the transcript’s capitalization, Barlow Condensed ExtraBold Italic, light ink and fine dark outline. Use changes in scale, entrance direction, color and drawn underlines for emphasis. Keep a quiet phrase before a big payoff. Leave a figure neutral when the picture already delivers it. Never adopt a fixed accent quota.
3. Edit the local JSON. Each entry in rows starts a new group. A second index holds a second line. Use zero-based indices in the measured transcript. Quotes are case-sensitive and include punctuation. In `beats`, list the first word index of each covered group in order, once. For a two-line group only the first row starts the group. Combine adjacent groups if the same picture and decision apply. Use `plain` for a quiet beat or `accent` when one or more exact phrases earn styling. The example uses “Maya Li took over. Sales rose 25 percent.”

```json
{
  "rows": [[0], [4, 6]],
  "units": [{"at": 0, "quote": "Maya Li"}, {"at": 6, "quote": "25 percent."}],
  "beats": [
    {"shot": "arrival", "groups": [0], "picture": "Unlabelled portrait enters", "choice": "accent", "why": "Mint links her full name to the portrait edge."},
    {"shot": "result", "groups": [4], "picture": "Gold sales bar grows on 25", "choice": "plain", "why": "Let the bar carry the change without a second moving highlight."}
  ],
  "accents": [{"at": 0, "quote": "Maya Li", "look": "green", "scale": 1.08}]
}
```

**Direct meaning across words.** First builds suggest editable `units` for likely names, brands and numeric amounts. Check capitalization guesses. Add other important phrases by exact index and quote. For example, protect `{"at":0,"quote":"Maya Li"}` and accent the whole quote in teal or leave both words neutral. A unit cannot straddle a row or receive partial styling. One measured onset still reveals each word. A shared underline starts on the last word. New builds expand a suggested cue to its full unit without choosing a treatment. Supply `captionUnits` on a clock to replace the suggestions. Existing direction files keep their choices, so add `units` when revising older cuts.

Choose plain, red, green, gold, money, rise or flourish. Scale ranges from 0.9 to 1.4. Choose a single row up to 24 characters when possible. Keep numbers and units together and use the second line for a qualification or a reversal. The graphic waits for the measured word onset. The red and green tokens use coral and mint. A flourish draws a gold underline in the same typeface. Check that caption motion follows each spoken cue without changing the channel lettering.

4. Rebuild with `python scripts/build_captions.py <clock.json> --require-direction` before production. It checks group coverage, shot context, reasoning and agreement between choices and styling. A quiet cut can pass with zero accents. A preview or existing edit can still run without the flag. On older edits add the beat decisions before production. Only rows, units and accents enter the renderer. Existing direction is preserved. After a rewrite, check indices and every row against the new transcript. Save reviewed direction under the episode and restore it next to the clock for rebuilds. Keep unapproved text local. Supply original words, generated captions.json as pages, the shared template and source seconds to CaptionGraphic. The first page carries the compiled direction. Old pages without that field keep the legacy treatment. The phrase SRT and progressive word SRT preserve original case.
5. Check full-size and phone frames at each visual handoff. Inspect the outline, line breaks, individual letter clearance, qualifiers, motion, and the final words before a cut. Play the complete export at 1x with sound. Check joins between voice takes before approving the clock. Record playback and remaining issues in the existing production checklist.

## Dependencies and smoke test

Use Python 3.11 or later with `python -m pip install -r requirements-framework.txt`, Node 22 and `npm ci --ignore-scripts`. Run `python -X utf8 -m unittest discover -s tests`, `npm run typecheck`, `node tests/test_motion_portable.cjs` and `node tests/test_reel_typography.cjs`. These checks use synthetic media and the fixtures already in the repository.

For a real caption build put the licensed font named in [captions.json](captions.json) under the ignored `public/ourbites-fonts/` folder. The builder checks its SHA-256. Keep private recordings outside public. Chrome, Playwright and a ProRes-capable FFmpeg are optional for [FilmCraft](FILMCRAFT-EDIT.md). The optional CLI path is read from FILMCRAFT_CLI. Configure FFMPEG if it is not on PATH. The film adapter supplies fps and frames alongside the measured words. The alignment tool produces review cues, never an approved delivery.
