# M1 integration of merged Concept C baseline · December 2

Justin directed that the merged protagonist/animation work be used in Alex's M1 work before PR #25 merges. Main `1006c00c0d58a38dba1ec4cae6110a9d676b489f` was fetched and merged into `codex/m1-full-short` as `0ff6bd8`, preserving the existing M1 work. The merged character source and reviewed baseline media remain intact.

## Evidence and concrete transfer

- [Complete integrated silent review](media/m1-observer-integrated-silent.mp4): 432×768, 30fps, 1,103 frames. The complete audible counterpart remains local in Alex's chat.
- [Representative before/after](media/m1-observer-press-before-after.mp4): **left before / right integrated**, 14.5–23.5s of the same M1 sequence. Both sides use the same sourced figures and caption clock. The portable comparison is silent; no private narrator audio is committed.
- The actual merged [Concept C observer film](media/concept-c-observer-film.mp4) was inspected through encoded frames at f30/150/240/370/430, alongside its source/evidence report. Its historical H1 values/audio and provisional caption data are not used in M1.

The new M1 review opts into the actual `OurbitesHostConceptC` and `defineObserverPerformance` / `observerAt` contract. It uses the original 646px proportions and waist crop in a stable **lower-right** corner. `src/m1-observer.ts` authors gaze, tilt, facial response and blinks against M1's own configurable six-shot clock. Eyes lead head and expression; the body remains neutral and never operates the graphic.

The transfer also changes presentation and motion: graphic framing is raised to protect the larger head and caption band; a separate world camera settles toward the ledger during sheet travel; a short post-landing underline emphasizes the completed entry; the supplied rear grid follows a continuous full-film clock rather than resetting within the financing sequence. The existing crank, sheet, receiving ledger and cash-caveat geometry are preserved. Different timing owners control the hero, camera, observer response and reading emphasis.

The caption band is unboxed and remains about 24 characters per group, with local citations under their graphics. Its new source-canvas top is 1130, above the cropped presenter. The review does not add a Dario insert or copy the baseline's large white caption card / repeated explanatory copy. All six shots retain the observing-presenter direction; selective appearances are not imposed as a new rule.

## Preservation and verification

The M1 episode manifest, selected narration preset, sound cue sheet and sound mixer are unchanged relative to `39e9f31`. No historical H1 amounts or audio were transplanted. The same complete existing narration/music/SFX stream is muxed onto the new visual cut; decoded PCM equality against the previous complete cut passes. Private audio hashes and render props stay in ignored outputs.

Passed:

- TypeScript and M1 motion checks, including original-host parity, all 300 accepted press-pose samples, release/landing continuity, original and current full-film cue clocks, 24-character grouping and the new waist-crop/head-clearance invariants.
- M1-authored observer performance sampled over both scene clocks: finite bounded pose values, stable layout and seek-independent API behavior.
- Merged observer, rig, paper-hinge and balance-contact regression suites.
- Twenty Anthropic Python regressions using `python -X utf8 -m unittest discover -s tests -p 'test_anthropic*.py'`. The initial Windows-default-encoding run failed two Unicode source-string assertions; UTF-8 mode passes without changing the assertions or scene data.
- Six updated M1 animation tickets, full MP4 decode and complete decoded-audio parity.

Inspected the actual integrated encoded film at all six beats and adjacent frames across the press cut, travel, landing, cash hold and compute cut. No sampled caption/head, source/figure or hero/presenter collision was observed. The complete film and representative comparison are review candidates, not an assertion of reference-quality creative acceptance.

**Coverage limit:** encoded frames, numerical checks and audio equality, not attentive continuous 1× playback/listening. Human review of the integrated result, final voice/caption approval, whole-film acceptance and release remain open. PR #25 stays draft; neither this local main integration nor PR #1's merge authorizes merging PR #25 or publishing.

## Reproduce

```powershell
npm run typecheck
node tests/test_m1_motion.cjs
node --experimental-strip-types tests/concept-c-observer.test.mjs
node --experimental-strip-types tests/concept-c-rig.test.mjs
node --experimental-strip-types tests/paper-hinge-motion.test.mjs
node --experimental-strip-types tests/balance-contact.test.mjs
python -X utf8 -m unittest discover -s tests -p 'test_anthropic*.py'
python scripts/validate_animation_tickets.py episodes/002/m1-animation-tickets.json
```

Render `M1FullFilmReview` with the current private M1 cue/caption props and `hostVariant: "concept-c"`. `hostVariant: "classic"` retains a classic-host comparison; `M1PressLedgerReview` retains the isolated accepted mechanism. The full-review default selects the requested Concept C integration without changing unrelated historical compositions. Supply the existing mixed audio as documented in the sound-pass report, or mux the unchanged audio stream onto the silent visual cut.

## Baseline 5ee727f public input/output hashes

- reviews/media/m1-observer-integrated-silent.mp4: SHA-256 67df82fc13d7b72785681eb571b6ea828d5cf3793665bd63bfb4f50a2988498e.
- reviews/media/m1-observer-press-before-after.mp4: SHA-256 e29a9a60df8e031de2c45825835e0d3264501deb7e6181c55e31cea9068a9ee2.
- src/M1AnthropicFilm.tsx: SHA-256 75ffef8b1ef5d37ffe0c1f130d6ab36ffe4267c7dc1b0fad58040cea1103944b.
- src/m1-observer.ts: SHA-256 7f6c2c67f954aef7cfcac886ee2d3835e3709b2fffb58992b7b3ebe2f53a8bca.


## Direct comparison with the actual supplied clips · December 2 follow-up

Sam supplied the actual local paths and verification hashes after the earlier integration. Both original files were located, verified and sampled directly: `ourbites_sample_2.mp4` (6.84s train/ticket recording) and `WhatsApp Video 2026-10-29 at 17.29.53.mp4` (9.62s editorial-collage recording). They are available on this machine; the earlier missing-reference qualification described the prior lookup, not permanent absence. Source recordings and extracted reference frames remain local and are not committed or reused as production media.

This comparison uses encoded samples at roughly half-second/one-second intervals and adjacent M1 cut frames. Times below are approximate clip-local landmarks, not a measured easing fit or a claim of attentive 1× playback/listening.

| Actual sample technique | M1 implementation / remaining gap |
| --- | --- |
| Train/ticket, about 0–2s: the ticket remains readable while the train moves independently along the lower rail. | M1's sheet, receiving ledger and separate camera already have independent timing. The accepted landed-charge and cash reading hold is retained rather than adding constant movement. |
| Train/ticket, about 4–6s: the ticket tilts, shrinks and moves into the next composition while the train returns at another scale. The recognizable object survives the reframe. | Found a concrete M1 defect at 16.72s: the charge card changed footprint, angle and position slightly at the valuation→press cut. Fixed this one handoff with camera-aware end/start pose matching and the same reusable card artwork. Source context remains local to the graphic. |
| Editorial collage, about 0–3s: rear board, paper exhibits and foreground focus move on separate layers, with the presenter in its own space. | The merged observer and M1 retain separate rear grid, world camera, hero and screen-space presenter/captions. Richer contextual layering/occlusion remains limited; this correction does not claim that broader reference-quality gap is closed. |
| Editorial collage, about 4–5.5s: a large note and the envelope handoff change the composition around the explanatory thought. | M1 has a motivated press→compute cut and a binder callback, but not the sample's broader object-led composition transformation. This remains a direction gap rather than a reason to copy its envelope or artwork. |
| Editorial collage, about 6–7.5s: staggered tiles settle, then selective red emphasis directs reading. | M1's post-landing underline follows the sheet settlement while the figure stays readable. It is a useful implemented focus cue; the timeline and soundtrack are retained. |
| Merged Ourbites observer implementation, inspected at 1/5/8/12.3/14.3s: corner framing, timed gaze/head/facial response, separate graphic motion and restrained colored rear grids. | Used as the actual implementation baseline via merged main 1006c00, the same character/performance APIs and M1-owned scene cues. Its old H1 financial values, soundtrack and provisional word cues are not transplanted. |

### Bounded evidenced fix

`m1ChargeApproach`, `m1PressInputPose` and `m1PressFraming` now share the actual incoming-card target. The last valuation frame and first press frame match screen position, rotated footprint, scale and angle through both world-camera transforms. The press's integrated input uses the same `Slip` artwork; the isolated classic proof remains unchanged. Feed, print, output-sheet flight, ledger arrival, current facts, caption/narration clock and soundtrack retain their previous behavior.

The new regression checks camera-transformed position, scale and angle at the seam in addition to the existing accepted press-path and landing checks. This is one sample-evidenced continuity correction on top of 5ee727f, not a restarted integration or new full-film redesign. No external reference art, wording, claims or soundtrack is used in the film. Integrated human review and the existing final-media gates remain open.


### Direct-sample follow-up output and validation

[Complete sample-checked silent film](media/m1-sample-checked-silent.mp4) and [handoff before/after, left 5ee727f / right corrected](media/m1-sample-handoff-before-after.mp4) preserve the earlier integrated deliverable as the baseline. The latter compares 14.5–23.5s, including the matched seam at 16.72s. The full audible counterpart remains local in Alex's chat.

Actual old/new adjacent frames at f501/f502 show the prior rectangular-to-tilted-card typography/footprint change and the corrected shared-card pose. Updated full-film encoding and decode pass; decoded complete audio remains identical to the earlier integration. TypeScript, the existing all-frame mechanism checks, the new camera-aware seam regression and ticket validation pass. Previous full-suite results remain attributed to 5ee727f; unchanged checks were not repeated for this bounded follow-up. Coverage remains sampled/adjacent encoded frames, not attentive 1× playback/listening of the original samples or finished film. PR #25 remains draft for human integrated-result review.

- reviews/media/m1-sample-checked-silent.mp4: SHA-256 ea5533278dd1d5244f7b155498d13fa0c53be4532af0db3ec08caa1691cd647f.

- reviews/media/m1-sample-handoff-before-after.mp4: SHA-256 f3acc752de0195c6805180670d43ba2979ceca5a505b1f136b513e3a8e10db61.
