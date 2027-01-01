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


## December 3 · response to Justin's actual-film review

Justin rejected the prior film's resemblance to Concept C and said the heavy facial outlines made the presenter look zoomed in. The earlier baseline integration is preserved as history, not accepted style. This pass uses the actual Concept C observer film's dark editorial opening, independent heading/qualifier/rule timing, changing graphic scales, serif counterpoint and graphic-led payoff instead of repeatedly filling a binder page. No historical financial values or copied reference footage/soundtrack is introduced.

### Observable changes in the complete cut

- 0–5.50s: supplied amber grid in dark mode; masked $104.04B figure arrives separately from the heading, underline and later financing tab. The period and filing source remain with the figure. Caption dark mode keeps the same words/times legible without a white card. No cash-burning metaphor is added.
- 5.50–10.68s: large financing heading, italic qualifier and line appear on separate cues; the original notes slip arrives/rotates/settles independently. The oversized binder container is removed.
- 10.68–16.72s: two unscaled directional curves draw with delayed note-value response, followed by the same charge-card handoff into the press. The visible qualifier explicitly says direction only/no scale and has been moved clear of the card. These curves are conceptual directions, not plotted financial data.
- 16.72–22.38s: accepted press geometry, feed/print/sheet flight, ledger arrival, separate cash caveat and matching input-card pose remain intact. Screen-space host/captions stay independent.
- 22.38–28.98s: original rack, expense card and source retained, with the supplied blue rear grid on its own shot clock. This is original illustration, not authentic company footage.
- 28.98–36.75s: the value/earnings relationship yields to a large serif profit question and separately drawn underline; the repeated closing binder page is removed. No additional narration or claim is added.

Presenter width changes from 646 to 560 with original SVG proportions, keeping more torso visible by cropping at local y390 rather than y350. It stays in the lower-right corner. An opt-in facial stroke multiplier .62 makes facial outlines/features 38% lighter in local coordinates; combined with framing, the face perimeter is about 6.75 source-canvas pixels versus 12.56 previously. This does not shrink the head independently, redraw the identity or globally alter the merged character. Default character markup remains identical across all five original poses and observer expressions in regression checks. New optical weight is selected only by this M1 cut.

### Reviewable output and actual coverage

- [Complete revised silent film](media/m1-concept-c-revision-20261203-silent.mp4).
- [Complete before/after, left efa85d3 / right December 3 revision](media/m1-concept-c-revision-20261203-before-after.mp4), both sides on the same caption clock.
- [Six-shot encoded comparison, top before / bottom revised](media/m1-concept-c-revision-20261203-shots.png), at 2.5/7.5/13/20.8/25.5/34s.
- [Actual encoded presenter crop, left before / right revised](media/m1-concept-c-presenter-20261203.png), same 7.5s narrative instant, no independent rescaling of the crop.

Latest full audible film stays local: `out/m1-concept-c-revision-20261203/ourbites-m1-concept-c-revision-20261203.mp4`. Complete 432×768/30fps encoding has 1,103 frames, 36.766s. Complete decode passes. Decoded complete audio equals the preceding audible cut exactly; narrator/music/SFX, cue clock, words and figures are unchanged. Private audio hashes/props/receipts remain ignored.

Inspected the actual encoded six-shot comparison, individual opening/revaluation/presenter frames, and adjacent f501/f502 across the press cut. Confirmed dark-caption contrast, visible qualifier, retained card pose, lighter face and original fallback assets. This is sampled/adjacent-frame coverage, not attentive continuous 1× animation/listening. No independent new style score or claim of matching the reference in full. Authentic assets, richer contextual staging, dynamic reading load and the user's integrated creative decision remain open.

Validation: TypeScript, all accepted press-pose/clock/caption-layout checks, camera-aware seam match, original-host parity, default Concept C markup parity, optional lighter-face regression, dark/light caption-theme check, observer timing/rig tests, six-ticket validation and git diff --check pass. No unrelated full Python suite repetition; earlier suite results retain their original revision attribution. Current-head CI must run after push; 69d7cb6's three successful workflows are baseline evidence, not this new head's result. The single live checklist is updated in the existing M1 director handoff. PR #25 stays draft; no merge/publication or milestone acceptance.


## December 3 · real-life assets, visual context and actual pose changes

Justin says9ba3366 is better but too little happens and asks where the real-life assets/background/pose changes are, since the production checklist already covers them. The requirement did exist; previous BLOCKED rows/fallbacks were an incomplete production outcome, not fulfilment. This pass resolves concrete source candidates instead of treating a written asset choice as delivered media. It does not claim that adding motion proves higher retention.

### New actual film content

- **Hook, .55–3.8s:** real archival photograph from the October25,2024 visit to Anthropic. Independently revealed/cropped image beneath the current loss figure, explicit ARCHIVE/2024 label and direct credit. It is company context, not footage of the financing,2026 filing or an implied endorsement. Its framing/exit has its own timing before the financing tab arrives.
- **Financing/value handoff,10.68s:** notes card now moves to a matching x/y/scale/rotation in the next shot, while the heading clears. The prior charge-card/press handoff at16.72s remains unchanged.
- **Compute,22.38–28.98s:** genuine NASA Pleiades2008 infrastructure photograph replaces the all-illustrated server scene. Separate photographic reveal/reframe and expense-card arrival on the existing cue. The $18.81B source/period stays with the financial figure; the photo separately says illustrative/NASA2008/not Anthropic, with creator credit. It is not evidence that Anthropic uses these machines or a visualization of its actual facilities.
- **Background progression:** supplied dark amber → ice-white → violet → teal → electric-blue photo stage → amber payoff. Rear plane, image framing and main graphics remain separately authored; no random colour pulse or automatic movement quota.
- **Presenter:** meaningful neutral/react/think/explain arm changes over authored .48s transitions, independently of gaze/head/face and all graphics. Stable lower-right560px proportional crop, lighter facial strokes retained. The corrected x500 anchor contains the open hand. Opt-in observer thinking wrist sits under the mouth; first-render eye occlusion is corrected. No idle gesture loop, physical graphic operation or character redesign. Existing callers retain the original pose markup.

### Source and reuse verification

Selected files, byte hashes, source/date/creator, verified terms and intended use are in [episode asset registry](../public/episodes/002/media/provenance.json), with [complete credits](../public/episodes/002/media/README.md). Historical discovery remains in the episode media plan; it points to this selected registry instead of becoming another parallel packet.

The Anthropic visit photo was checked on both its Commons description and the actual [DSIT publisher page](https://www.flickr.com/photos/dsitgov/54099081629), whose licence link resolves to [CC BY2.0](https://creativecommons.org/licenses/by/2.0/). Creator: Alecsandra Dragoi/DSIT; Crown copyright. Source EXIF also identifies Open Government Licence. Cropping/reframing is disclosed, full source/title/license are retained, and shortened credit is directly under the image.

The [Pleiades image description](https://commons.wikimedia.org/wiki/File:Pleiades_supercomputer.jpg) identifies Marco Librero/NASA Ames, October8,2008 and PD-USGov-NASA. [Current NASA editorial media guidance](https://www.nasa.gov/nasa-brand-center/images-and-media/) was independently checked. The historical exact gallery link now redirects to a gallery index; that limitation is recorded. NASA imagery is used as factual illustrative context, not promotional branding or implied endorsement. No identifiable people occur in that image.

A different No10 Dario2023 portrait was **excluded**: Commons advertises CC BY2.0 but its [original publisher](https://www.flickr.com/photos/49707497@N06/52922227897/) currently links to CC BY-NC-ND2.0. Neither that image nor the older Getty/TechCrunch/CBS candidates is in the render. No paid acquisition, fabricated authentic image or unverified broadcast excerpt.

Source/terms verification supports this draft; it does not invent human final rights/context approval or authorize publication. The complete credits travel with the local cut as MEDIA-CREDITS.md and are embedded as MP4 comment metadata, including source/license links and transformations.

### Reviewable output and coverage

- [Full revised silent film](media/m1-real-media-20261203-silent.mp4).
- [Whole-film comparison: left9ba3366 / right real-media and pose revision](media/m1-real-media-20261203-before-after.mp4).
- [15 actual encoded samples](media/m1-real-media-20261203-shots.png), at1.4/2.8/4.2/7.5/10.6/12.5/15/18.5/21/23/25.5/27.5/30/33.5/35s.
- Full audible cut local in Alex chat: `out/m1-real-media-20261203/ourbites-m1-real-media-20261203.mp4`.

Actual checked export:432×768/30fps,1,103frames,36.766s. Complete decode and decoded full-audio equality with9ba3366 pass: no narration/music/SFX, word timings, current nine-month figures/cash caveats or accepted press geometry changed. Private audio/props/hashes remain local. Inspected the15 encoded frames, individual archive/compute/presenter checks, adjacent10.67/10.70s card handoff and16.70/16.73s press handoff. Confirmed real image inclusion, small local credits/context labels, financial source placement, lighter face, contained hand gestures and retained card seams. Coverage remains sampled/adjacent frames; attentive continuous1x playback/listening, final caption sync, human image/context/style acceptance and audience retention data are not claimed.

Passed local TypeScript, accepted graphics/clock/caption/seam tests, default Concept C markup parity, lighter-face/dark-caption checks, new financing match and bounded body-pose clock checks, observer/rig tests, six-ticket validation and diff check. Shared checklist gains an explicit progression row and says a fallback cannot fulfil a requested real-life-asset requirement; new episode workspace tests pass8/skip1. Existing ONE live checklist is updated by actual rendered inclusion. No unrelated full Python suite repetition. New-head CI remains to run after push; all older CI belongs to its stated revision. Keep PR25 draft; no merge/publication or M2/M3 unlock.


## Photo framing · requested December 3, closeout December 5

Justin requires soft rounded frames for real-life assets rather than raw rectangular imports. Both photographs now use the shared `src/framework/motion/EditorialMediaFrame.tsx`:32px outer/25px inner radius,6px light surround, fine edge and restrained12px/28px shadow at1080px canvas width. The shot-owned image crop/reveal is nested inside the rounded mask, so settled corners stay rounded and the soft shadow remains outside. Small source/context credits stay directly below the frame. The source photograph bytes are unchanged.

This default is recorded in the production skill and live checklist template, and both affected M1 tickets/asset presentation records are updated. The existing ONE M1 handoff remains the working checklist; no parallel packet or new PR.

[Updated complete silent film](media/m1-framed-media-20261203-silent.mp4) · [Encoded framing comparison, left raw/right framed; hook above/compute below](media/m1-framed-media-20261203-comparison.png). Full audible cut local in Alex chat: `out/m1-framed-media-20261203/ourbites-m1-framed-media-20261203.mp4`, with MEDIA-CREDITS.md alongside and full source/licence comments retained in the MP4 metadata. Render was produced December3; actual closeout/frame inspection completed December5.

Inspected actual settled image frames at2.8/23.0s and reveal states at.8/22.7s. Rounded clipping, light border/shadow, existing credit placement and caption clearance are visible in encoded output. Complete432×768/30fps/1,103-frame36.766s decode passes; full decoded audio equals fa0eb5e cut exactly. All other graphics/poses/facts/clock/words are retained. Earlier local checks for this exact styling source passed TypeScript/M1 regressions, workspace8pass/1environment skip and git diff --check; no needless rerender/repeated suite on resume. This is sampled visual coverage, not new attentive1x playback/listening or human final approval. New-head CI remains pending; older CI is not carried forward. PR25 stays draft, no merge/publication.


## December 5 · continuous checkered background and edited cutout

Justin asks that the checkered background always remain visible at higher opacity, with gradual rather than abrupt whole-colour changes, and explicitly permits background-removed/edited cutout assets. Current M1 now uses .72 supplied-texture opacity (previously .45 light/.58 dark), removes the lower cream washout, and gives every shot the same continuous rear-plane travel. `src/m1-background.ts` blends tints over1.8s centered on each foreground cut, using smooth endpoint timing. The dark-to-light passage goes through a warm midpoint rather than muddy neutral grey; hook figure typography clears before lightening. Pattern geometry never restarts at a foreground cut. Shared EditorialGrid options are opt-in, preserving older composition defaults.

The closing question gains a natural-alpha upper-torso cutout derived from the licensed2024 DSIT archive photo, with a small **Edited archive2024**/creator/licence credit directly beneath. This is an AI-assisted background-removal/extraction edit, not pixel-exact source photography. Original source retained; source/terms, derived-from ID, SHA256, tool/prompt and limits recorded in the existing [selected registry](../public/episodes/002/media/provenance.json). Human likeness/context review remains pending. No new pose/action, quote, lip-sync, endorsement or historical event is asserted. The photos retain their rounded frames; cutout edges/shadow are an explicitly permitted alternative treatment. Production skill/template and the ONE live M1 checklist record both directions.

[Complete silent cut](media/m1-background-cutout-20261205-silent.mp4) · [Whole-film before/after, left ebbc59c / right current](media/m1-background-cutout-20261205-before-after.mp4) · [18 actual encoded samples](media/m1-background-cutout-20261205-shots.png). Full audible cut local in Alex chat: `out/m1-background-cutout-20261205/ourbites-m1-background-cutout-20261205.mp4`, with complete credits alongside and retained/extended in MP4 metadata.

Actual samples inspected at2.8/4.7/5.2/5.48/5.52/6.3/10.5/10.8/15.8/16.7/17/20.8/25.5/28.7/29/33.5/35/35.8s, covering the dark/light transition, later tint changes, existing card/press staging and cutout/caption/presenter clearance. Grid remains visible in exposed lower-frame regions, colour changes interpolate through cuts, rounded photo treatment remains, and edited-cutout context/credit is visible. This is sampled encoded-frame inspection, not attentive continuous1x animation/listening. No full reference-equivalence, retention result or final human approval claimed.

Complete432×768/30fps/1,103frame36.766s decode passes; full decoded audio equals ebbc59c exactly. All existing facts, caveats, original source-image bytes, photo licences, rounded frames, accepted press mechanism, word times and narration/music/SFX retained. TypeScript, all M1 mechanism/clock/card/host/caption/body regressions and new continuous-grid-clock/tint-boundary checks pass; all selected asset hashes match; six-ticket validation, workspace8pass/1environment skip and diff checks pass. No unrelated full Python-suite repetition. New-head CI not yet verified; older green CI remains prior-head evidence. Keep PR25 draft; final human caption/voice/image-context/style/rights gates remain open, no merge/publication.


## December 5 · music off, credit-free visuals and relevant assets only

Justin's latest steering overrides prior sound/asset choices: remove background music unless a specific verified trending track is selected; remove source quotes under assets; the cutout is weird and assets must make sense. No verified trending track is selected, so current music is OFF. No replacement track was searched, licensed or fabricated.

The shared sound helper now supports explicit `music.enabled:false` and defaults OFF when unspecified. That path returns an exactly zero music component without loading a music asset. It retains the original narration input and five relevant effects on their exact prior cue positions/gains. The page-turn cue is retired because the current payoff has no page flip. Private hash-bound receipt verifies unchanged narration source/duration, zero music component, five retained cues and safe peak; final staged Remotion props point at the new narration/SFX-only WAV. No voice resynthesis, processing or retiming.

The closing edited cutout is removed, and the2024 handshake image is retired because it does not explain the reported loss/accounting mechanism. Those prior assets remain in the registry/history as explicitly rejected/retired, not selected. `current_render_assets` contains only the NASA infrastructure photograph. It directly supports the running-cost explanation, retains its rounded treatment, and has a small on-image **Illustrative infrastructure** qualifier so it does not claim to depict Anthropic's actual equipment. Original loss typography and the financing-tab cue at2.2–3.0s supply the hook progression without photographic filler.

All on-screen source/licence/creator footers under current assets/graphics are removed, including SEC citation lines. Full financial sources, creator/source/licence/edit attribution are in the [current export credits](../public/episodes/002/media/README.md), accompanying MEDIA-CREDITS.md and MP4 comment metadata. Essential reporting periods, cash/noncash qualifications and illustrative context remain in the film. The isolated historical press proof keeps its own old footer; it is not the current full-film composition. Shared production/director/viewer instructions, sound cue sheet, selected registry, tickets and the ONE live checklist record this direction to prevent silent reintroduction.

[Current complete silent film](media/m1-clean-cut-20261205-silent.mp4) · [12 actual encoded samples](media/m1-clean-cut-20261205-shots.png). Full audible current film local in Alex chat: `out/m1-clean-cut-20261205/ourbites-m1-clean-cut-20261205.mp4`, with the complete credits alongside. The public silent film does not demonstrate audio removal; that is supported by the actual private mix/component checks and full local audible cut.

Actual encoded samples inspected at1.4/2.8/4.7/7.5/13/16.7/20.8/23/25.5/30/33.5/35.8s. Confirmed no handshake/cutout/source footers, retained financial/illustrative qualifiers, relevant framed infrastructure photo, persistent checkered background, smoother colours and independent presenter. Complete432×768/30fps/1,103frame36.766s decode passes; final video stream matches the checked visual render exactly. New mix is intentionally different from previous music-enabled audio; do not claim old/full-audio parity. Narration input and five retained cue settings match the previous private receipt. No independently verified attentive1x listening/playback, final caption sync, retention result or human creative approval inferred.

Passed TypeScript/M1 mechanism/clock/card/host/caption/body/background regressions, six audio tests including exact-zero/default-off and invalid enabled state, workspace8pass/1environment skip, six-ticket validation and diff check. No unrelated full Python suite repetition. New-head CI not verified; earlier green CI stays attributed to its own revision. PR25 remains draft; no merge/publication or M2/M3 unlock.
