# Concept C — isolated port and second acting proof

Date: 2026-11-12. Temporary repository until 2026-12-01: Jckit/media-ourbites.
Origin: [source draft PR #65](https://github.com/jcbandc-arch/media-creator-outbites/pull/65), exact head `4e0d6c28833b7a9a4e895bfaa7f93df7b756cd06`.

Human selection: **C rather than D**. This port intentionally excludes historical A/B/D explorations and never replaces the existing production host.

This change provides:
- Selected 2D Concept C presenter, preserving its existing five authored poses;
- 5-second matched-pose current/C comparison and fictional price-tag cameo;
- 4-second fictional €20 → €40 test with synchronous amount and before/after label;
- **NEW 5-second receipt test** with a different scene-scale target (actor space x325,y224), gaze-before-reach, delayed value change, and a visible 28-frame arm release;
- Two-target regression exercises of the shared `pointTarget` actor coordinate. No copy/paste of a separate host design, no 3D.
- Dedicated temporary-repository Actions CI: typecheck, layout, phone-scale H.264 render/probe and artifacts.

Creative limitations: The second test is a synthetic scene. A rendered pass does not establish natural live playback, source-media rights, audience retention or readiness to replace the canonical host. Review at 1×, looking for arm/hand pops, collisions with fee value and unreadable labels. Production `src/OurbitesHost.tsx`, episode, approved finance and narration remain untouched.

Do not merge or publish without human character/motion approval. Source PR #65 remains unmodified. Move future development through this temporary draft PR until original Actions allowance resets.

## 2026-11-12 rendered frame review and layout repair

First successful temporary-repo CI: [run 43223725907](https://github.com/Jckit/media-ourbites/actions/runs/43223725907), [artifact 13946279516](https://github.com/Jckit/media-ourbites/actions/runs/43223725907/artifacts/13946279516). TypeScript/layout and the 4s+5s+5s Remotion proofs passed. Encoded video frames were inspected at f10/35/60/78/89/90/109 for the price interaction and f10/35/60/85/94/110/130 for the receipt interaction. Price before/after labels change atomically, and the selected character remains intact.

**Observed defects in new receipt proof:** subtitle collides with three-line heading, and pointing finger intersects "SERVICE FEE" text. Corrected subtitle top coordinate (478 → 572) and target (x325,y266 → x325,y224) to contact the receipt's dashed separator rather than the text. Re-render and inspect the repaired frames before creative approval; actual full-speed animation and narration remain unassessed.

**Re-render QA:** [temp Actions run 43224255863](https://github.com/Jckit/media-ourbites/actions/runs/43224255863) succeeded after the repair, [artifact 13947755995](https://github.com/Jckit/media-ourbites/actions/runs/43224255863/artifacts/13947755995). The encoded receipt f35/f60/f85/f94/f130 confirms the subtitle now sits below the heading, the hand acts near the dashed separator, the fee amount/label change together at f94, and the arm retracts by f130. **Residual visual critique:** at f85 the palm still crowds the left edge of the fee row, and the scene still reads as an isolated infographic rather than an accepted cinematic shot. Keep draft and do not promote to canonical. This is sampled-frame QA, not 1× full-speed motion approval.

## 2026-11-12 — acting-rig repair after PR #1 review

At source head `7a9ce95b`, the review identified a single interpolated arm bend, a fixed final finger angle in intermediate path math, hardcoded receipt gaze and receipt-label occlusion. Implemented one reusable bounded rig change: `ConceptCPointRig.ts` now solves a per-frame fingertip curve, backs out the wrist at the current hand angle/extension and bends the sleeve through an articulated elbow. Both proof timelines drive gaze from the same actor-space target. The price proof retracts after the reveal; the receipt moves to x510/y910/530w with a later/lower evidence target (375,260), keeping its text column separate from the hand's travel.

Contract tests in `tests/concept-c-rig.test.mjs` check exact endpoint contact, continuous path, two joint lengths at contact, target-dependent gaze and pessimistic receipt text-column clearance. CI additionally renders both 432×768 clips. **Human visual review remains necessary**: tests cannot determine professional acting quality, media rights, comprehension or audience response. Production host and all other episode content remain unchanged.

## 2026-11-12 — object-led paper reveal (review → bounded implementation)

**Before-review evidence:** exact-head `3ecaeaac93e917ffa9d3aedc5700be1e08607d8d` encoded `acting.mp4` f0/18/35/45/60/75/84/90/102/118 and `receipt.mp4` f0/18/35/45/60/75/84/90/102/118 at 432×768. The selected Concept C is recognizable and its fingertip no longer occludes important text, but paper cards are immobile after their entrance; values simply substitute on a fixed graphic. This is a *motion storytelling* weakness, not proof of viewer abandonment. Existing typography remains legible.

**One coherent hypothesis:** keep the original persistent ticket/receipt and selected rig, but make the paper itself react after the contact beat. A reusable `PaperHingeReveal` rotates an *inset paper face* around its left edge (simple 2.5D). Before amount+status depart together, then after amount+status enter together; no overlapping contradictory pairs, replacement asset, background clutter, new character or generic full-screen wipe. Reuse the same component in price and receipt synthetic fixtures at different dimensions and states. Timing follows the existing fingertip approach/hold, then delayed facial recognition and return. `paper-hinge-motion.ts` owns pure, frame-deterministic state and separate tests check face coherence at every frame and the midpoint.

**Review gate:** check f84–101 price and f88–105 receipt from *new encoded MP4*, especially paper hinge edge-on, hands/ink contact, semantic pairing, mobile font legibility and frame discontinuities. Do not claim acceptance from passing CI, nor full-speed motion/retention from sampled frames. Production host, financial episode and original PR #65 remain untouched. The fixture still intentionally lacks narration, a verified business mechanism and a final editorial environment.

## 2026-11-12 — user elbow-motion correction (source head f8812328)

**Human review:** "The elbow animation does not look right." This supersedes automatic geometric approval of the old rig's visual bend, not the Concept C appearance selection. Before editing, inspected the latest actual 432×768 price and receipt encoded videos, including elbow crops f37/49/61/72/79/86, f96/110/118 and equivalent receipt frames. The elbow was a **hard SVG corner** from `M243 276 L elbow L wrist`. The fixed two 72-unit segment IK placed the elbow far above the shoulder-wrist axis: ~87° turn at final price contact and ~93° turn at receipt contact. This made a sharp, puppet-like triangle; the early price fingertip control point also pulled the wrist upward prematurely.

**One bounded fix:** `ConceptCPointRig.ts` now uses a small 11.5→14-unit screen-up elbow offset around the shoulder–wrist midpoint and draws the sleeve through the computed elbow using two cubic Bézier segments sharing the exact tangent at the join (C1 continuity). The fingertip follows the same target but takes a restrained, midpoint-directed arc that avoids mid-reach forearm folding. Existing facial acting, target/gaze contract, paper hinge, receipts/prices and static pose silhouettes are preserved. No new style or episode.

**Automated regression:** `tests/concept-c-rig.test.mjs` now samples 101 normalized frames for **both** targets, checking elbow angular bounds, segment length bounds, elbow/fingertip frame-to-frame continuity, curved SVG sleeve path, exact final contact, gaze and text clearance. Workflow renders targeted before/after elbow frames for human QA. A geometry test or green CI is not a claim that motion feels natural; compare actual encoded frames and 1× playback before promotion.

## 2026-11-12 — outfit refinement (selected Concept C)

**Review before edits:** inspected the latest exact-head `2746d29e` pose-0 432×768 comparison, matched scene-scale cameo and host SVG. The prior overshirt is visually a heavy blazer: a high-contrast white wedge runs from neckline to bottom hem and reads like a tie; oversized V-lapels/pocket/button details compete in the tiny host silhouette. The ink-black sneakers blend into equally dark trousers. These are visual hierarchy concerns, not evidence of viewer retention.

**Bounded implementation:** preserve the user's selected Concept C face, head, ink/cream/teal palette, jacket outline, trouser/foot coordinates, sleeves/hands, rig and all five pose compositions. Replace the long white V with a short cream crew neckline; simplify the oversized lapels into compact tonal overshirt collar tabs; replace multiple strong seams with a narrow placket and quiet shirt/pocket/hem details. Contrast the existing trainer shapes with a light fill and ink outline, keeping the exact shoe geometry. The single orange stitch tab is a restrained existing-brand accent, not a new graphic layer. No 3D shading or animation is added to clothing and the active arm path remains identical.

**Validation gate:** compare the same 5 poses and cameo at 432×768, inspect price/receipt contact and arm release, and verify cloth lines remain legible without covering the face or moving forearm. Typecheck, render and layout checks cannot prove the wardrobe is creatively approved. Keep PR draft until the user chooses the outfit visually.

## 2026-11-13 — selected Concept C final workwear direction (human request)

**New explicit direction:** reverse-engineer a distinct 10/10 Ourbites outfit: modern editorial workwear, proper layered warm-cream crewneck beneath an open cropped teal overshirt, more cloth structure but not more ornament, asymmetrical placket and exactly one chest pocket with a small orange accent, tapered navy trousers and restrained off-white/navy shoes, cuffs attached to the moving wrists. This is an outfit iteration, **not approval of full character, episode integration or publication**.

**Frozen visual diagnosis:** the preceding smart-casual attempt (`6e62bb4f`) simplified the jacket to an almost uniformly teal rectangle; its tiny white collar looked detached from an undershirt, and white shoes competed with the face. In scene-scale cameo, stitching, neckline and materials became ambiguous. Preserve current head/face/hair silhouette, character proportions, five poses, gaze, target-locked elbow and wrist geometry, paper hinge, characters/episode outside this proof.

**Implementation:** replaced only the existing Concept C outfit SVG layers. Shortened jacket hem without moving shoulders, leg paths or actor anchors; gave the cream T-shirt its own continuous front panel and true crewneck, then overlaid split workwear fronts and a compact collar. Added one darker side plane, a small asymmetrical front seam, one pocket and pocket-attached orange tab. Both cuffs are projected from actual shoulder-to-wrist positions (including target-following wrist), not painted to the static torso. Changed trousers to ink-edged navy and cream-white shoes to muted stone with restrained navy uppers. This is all code-driven 2D vector styling, no image bake, animation library change or outfit randomness.

**Acceptance gate:** compare five matched poses and scene-scale cameo against the prior successful candidate, inspect both evidence interactions with moving cuffs at 432×768. Check no head/neckline collision or detached cuffs, sleeves/hand remain coherent and the shoes are visually distinct but not bright. Technically passing tests does not equal human approval; PR remains draft and original PR #65 untouched.

### 2026-11-13 same-turn render correction: visible T-shirt proportions

The first workwear render (commit `b47b740a`) passed technical checks but showed a narrow rectangular white stripe instead of the intended visible crewneck/T-shirt. The single pocket was squeezed against the right jacket edge. This was observed in the actual encoded `HostConceptCReview` neutral pose at 432×768, including a torso crop. The repair widens the visible shirt opening toward the hem, flares the overshirt fronts instead of keeping vertical edges, shifts the one pocket to the wider left front, and moves the small orange pocket tag with it. Face/limbs/target-locked arm/cuffs and all five pose shapes remain unchanged. This is one visual refinement inside the original bounded wardrobe task; compare the exact render before treating it as approved.

## 2026-11-15 — director-level review: stop polishing in isolation

User requested a critique "as if you were me" and an implementation derived backward from the desired production look. Inspected latest exact PR head `ca45df4cb994b8346cd1d56cb78c3283149c7ef9`, final 432×768 five-pose sheet, real scene-scale illustrative cameo, acted price/receipt proofs, `skills/ourbites-viewer/SKILL.md`, current authoritative `styles/OURBITES-HYBRID-EDITORIAL.md` and original episode 002 source.

**Observed, pre-implementation:** while the outfit improved, the proofs remain isolated fictional price-card scenes with low mechanism density and a static billboard aesthetic. `HostConceptCCameo` is NOT an existing Anthropic shot. In an actual Ourbites Short the actor is only ~278 SVG units wide on a 1080-wide stage (~111px in 432 output), so close-up outfit refinements have diminishing returns. Main unknown is **integration into genuine multi-layer editorial scenes, with active expression and without covering footage or captions**. No data supports a retention claim. Review at full 1× audio and same timestamps against canonical.

**Single bounded hypothesis:** use the existing AnthropicEditorialDepth business explanation, *not a fabricated new scene*, with a variant-only Concept C character at the exact same persistent screen anchor. Reuse episode 002's verified H1 dataset, existing balance, grid/depth animation, original voice WAV files at 1.1×, source captions and Dario illustration. Do not replace the default host. Render an exact same 213-frame excerpt of "But wait ... Still serious" in canonical and Concept C variants, with corresponding phone-size stills. In Concept C variant, keep one continuous facial/gaze + smooth target-driven reach/release cycle toward the existing balance base; avoid a pose snap between think/explain/point.

**Protected:** no edits to source amounts, stage coordinates/graphics other than character layer, approved media manifest, narration, original `AnthropicCharacter`, current actor source, or canonical default. This is an isolated *visual integration test*, not art approval, a finished episode, or permission to merge. Source art contains original graphics; no cleared third-party photos/videos are present.

**Post-render acceptance gate:** inspect exact source frames (0/29/60/90/120/164/208 relative to excerpt), verify same data/narration/caption state, face and shirt at actual size, no character/graphic/source/caption collisions, no arm pop from prep to point to release. Check 1× human motion/audio before promotion. Compare observed defects vs baseline; if design remains too visually flat, do not add more clothing details.

### Exact-head real-episode gate completed — 2026-11-15

The `AnthropicSceneCurrentHost` and `AnthropicSceneConceptC` compositions now render the exact same 213 frames of the existing `AnthropicEditorialDepth` episode for a fair *phone-size and narrated* A/B comparison. First successful temporary repo run `43729511879`, artifact `14167657938`. PCM audio SHA match proves the voice/speed is identical. At matched f0/29/60/90/120/164/208, Concept C stays in the original lower-left host slot and performs one continuous skepticism→reach→recognition→release cycle during the balance, while captions, numbers and background animation remain the existing episode-owned artwork. Matched-frame creative read: clearer human adult character; still not as instantly iconic as the original minimalist silhouette, clothing detail largely disappears at 432px, and the actor is only marginally integrated into the mechanism. This is an **actual prior episode test** (not a synthetic card), still a preview with provisional word timings and rights/appearance gates. No canonical-host replacement or merge.

### 2026-11-15 — Concept C physical balance intervention

The real-scene integration review found the host pointed beside the comparison balance without touching it. In the isolated Concept C variant only, add a small scale-base control physically aligned to the SVG hand tip. Connect the source-timed press to the existing balance beam angle while leaving the factual figures and narration entirely unchanged. Avoid additional cards/labels, render the original A/B 213-frame pair, verify continuous finger/control coupling and protected caption areas, and preserve the default canonical composition.

### 2026-11-15 — physically coupled balance animation validated

Exact code head `c5b34be8`; CI run `43734563232` passed, render artifact `14170395824`. One target-specific shared `balance-contact.ts` makes the actual fingertip press a 44×34 world-pixel teal control tethered beneath the existing balance, then tilts and settles the existing beam. Same source facts, captions, Voice A WAVs and original host. Matched encoded frames f124/131/139/146/156/172/188/206 confirm the approach/contact/responsive tilt/release without new number/label occlusion at 432×768. This is a local readability and agency improvement, not final professional quality or measurable retention. Details in `reviews/viewer/20261115-ConceptC-real-episode-gate.md`.


## 2026-11-30 — Sam takeover: observer-ready production draft

**Authority / scope:** Justin requested completion of the protagonist remodel. Original issue #64's November 11 amendment selected Concept C after the full reset; later workwear decisions preserve that design. The November 26 M1 direction supersedes mandatory prop interaction: the host observes. This batch finishes an opt-in acting draft; it does not replace the canonical host, alter Alex's M1 film/audio or unlock M2/M3.

**Frozen finding:** PR head `bdb0fd8` had readable selected artwork but its neutral face could not express skepticism or recognition independently of a pointing body pose. Its real-story proof pressed a tiny scale control, contrary to the current observer direction. Acceptance for this batch: at least three distinguishable facial states without captions; eyes/head/expression timed independently; no contact or floating body in observer mode; reuse with the host on the opposite side; unchanged original host/legacy contact proofs/narration; real MP4 evidence.

### Delivered

- Four morphable facial states: neutral, skeptical, concerned and understood. A single mouth and brow geometry interpolates; no duplicate-face crossfade. Eye masks keep pupils inside the white through sideward glances/blinks.
- Authored gaze arrives before head inclination and facial recognition. Blinks are explicitly timed; no idle loop, randomness, continuous bobbing or fabricated lip sync. Feet/hands stay planted in observer mode.
- Full historical Anthropic sequence with Concept C observing: [narrated draft](media/concept-c-observer-film.mp4), 475 frames / 15.83s, 432x768 at 30fps. Fire, figures, Dario, caveats, original Voice A and 1.1x source clock remain intact. This is a character integration fixture, **not Alex's new nine-month M1 film**.
- [Matched observer excerpt](media/concept-c-observer-excerpt.mp4), 213 frames / 7.1s, for comparison with the previous contact version from artifact 14170395824.
- [Opposite-side receipt scenario](media/concept-c-observer-receipt.mp4), 240 frames / 8s: different leftward targets, medium host framing, synthetic fee/total reveal and slower reaction timing. Clearly silent/fictional, not a second sourced episode or M2 proof.
- [Expression sheet](media/concept-c-observer-expressions.png), [adjacent blink frames](media/concept-c-observer-adjacent.png) and [input/output hashes](media/concept-c-observer-evidence.json).

### Small production interface

`OurbitesHostConceptC` keeps its existing five poses, proportions, costume and optional contact rig. New optional `expression`, `expressionFrom`, `expressionMix` affect only the face. Omit them to retain the legacy face.

```tsx
const acting = defineObserverPerformance({
  cues: [
    {at: 0, gaze: [0, 0], expression: 'neutral', headTilt: 0},
    {at: 1, gaze: [0, 0], expression: 'neutral', headTilt: 0}, // hold
    {at: 2, gaze: [-8, -4], expression: 'skeptical', headTilt: -2},
    {at: 3, gaze: [-8, -4], expression: 'skeptical', headTilt: -2},
    {at: 4, gaze: [0, 0], expression: 'understood', headTilt: 0},
  ],
  blinks: [1.3],
});
// Define the performance once, outside the render component.
<OurbitesHostConceptC pose="neutral" {...observerAt(frame / fps, acting)} />
```

Cue times are **settled endpoints in seconds**, strictly increasing; repeat a state to hold it. Gaze uses actor-local eye offsets (x +/-8, y +/-5), tilt +/-5 degrees. Keep cues at least ~0.6s apart for this restrained acting style; the helper does not infer a story or choose reading holds. Existing Anthropic cues live in its proof module and consume its **source-audio clock** (`frame/fps*1.1`); the receipt consumes composition seconds. Do not mix those clocks. Do not mirror the artwork to change its screen side: author the gaze direction instead. Preserve the 360:520 aspect ratio and test at actual placement/phone size. No source facts, company names or narration live in the shared controller.

Opt in with `hostVariant="concept-c" hostPerformance="observer"`. Both props are required on the existing Anthropic component; default/canonical and legacy Concept C contact behavior are preserved. New compositions: `AnthropicConceptCObserver`, `AnthropicSceneConceptCObserver`, `HostConceptCObserverReceipt`, `HostConceptCExpressionSheet`.

### Actual verification and remaining gate

Passed TypeScript, 20 Anthropic regression tests, new invalid-cue/seek/fps/boundary tests, existing rig/contact/hinge tests and framework layout. Canonical host/stage and package/lockfile hashes remain unchanged. Current-host and observer excerpts decode to the identical PCM SHA256 `6ffb0d7981198d0a6f2c3cfc74af4ecbc8d0d84e039ff9be84ea2cbddfcc5487`, also matching the prior CI export. Matched encoded f139 differs outside the actor mask by <0.64/255 mean per channel (H264 encoding variation); the observer removes the opt-in button and uses the canonical scale choreography.

Viewed the expression sheet and decoded film f30/150/240/300/370/430, all f87-98 around the blink, excerpt f131/139/164/206 and receipt f25/65/112/140/165/220. Distinct concerned/skeptical/recognition states read at phone scale; no sampled hand/text collision or blink ghosting. The opposing-side performance preserves the artwork and keeps hands clear of the receipt. This is a useful acting improvement, not a redesign or proof of reference-level film editing. Anthropic's small cameo still limits facial subtlety; the receipt's medium framing reads more strongly.

**Coverage limit:** encoded frames/probes/audio hashes, not attentive continuous 1x playback or listening. Studio started but the in-app browser timed out. The local renderer required the installed Chrome and an explicit bundle because the sandbox temp path contains `!`; local rendering then required permission for its localhost browser connection. No code change was made to bypass these environment limits. No human acceptance, updated financial source approval, measured-caption approval or publication is claimed.

Reproduce: `npm ci --ignore-scripts`, `npm run typecheck`, `node --experimental-strip-types tests/concept-c-observer.test.mjs`, then `npx remotion render src/index.tsx AnthropicConceptCObserver out/observer-film.mp4 --scale=0.4 --codec=h264 --concurrency=2` (replace composition for the other proofs). Existing Concept C workflow now renders all new proofs and checks audio parity alongside the retained legacy tests.

**Disposition:** implementation-complete production candidate, pending Justin's normal-speed character acceptance. Keep PR #1 draft; no merge or canonical promotion. If accepted, Alex can opt into this character contract in his owned film as a separate coordinated integration.

## 2026-12-01 — larger corner presenter, sources beside the evidence

Justin requested removal of the bottom source strip, small citations directly below the relevant graphic, and a larger protagonist in a lower corner. Starting from `7eb9747`, Sam changed only the opt-in observer compositions. Acceptance: readable larger face, left/right corner reuse, clear figures and captions, local source attribution and unchanged narration/canonical/contact variants.

The Anthropic observer grows from 278 to 400 source pixels wide (+44%) and sits nearer the lower-left edge. Captions move down 80 source pixels to preserve the full-body silhouette. The distinction graphic moves up 65 pixels to clear the enlarged head. The receipt proof uses a 450-pixel actor (+36%) in the lower-right corner. Costume, facial performance and body proportions are unchanged.

The detached financial-source footer is removed in observer mode. A 26-pixel citation now sits beneath each relevant financial figure or explanatory graphic. The separate provisional-caption preview disclosure remains; the cash-metaphor caveat remains next to the cash. The synthetic receipt keeps its explicit fictional label.

**Reusable placement rule:** use the existing character `width`/`height` props at the original 360:520 aspect ratio; choose one lower corner and keep it stable across shots. Reserve caption space below the feet and check the enlarged head against nearby graphics at phone size. Put source credits underneath the specific evidence, with quieter typography than the figure. These are authoring rules, not a new layout engine or permission to replace the canonical character.

Re-exported the [full film](media/concept-c-observer-film.mp4), [excerpt](media/concept-c-observer-excerpt.mp4), and [receipt](media/concept-c-observer-receipt.mp4). [Matched before/after frames](media/concept-c-corner-comparison.png) and the refreshed adjacent-frame strip document the change. Inspected encoded 432x768 frames at film f30/150/240/370/430, receipt f165 and film f87–98; the first still pass exposed a distinction/head collision, corrected before final encoding. The financial values, Dario, payoff and captions remain readable in these samples. The presenter still intentionally occludes the decorative curve's lower tail; numeric evidence is clear.

TypeScript, 20 Anthropic regressions, observer timing tests, framework geometry checks and `git diff --check` pass. Full film and excerpt decoded narration PCM each match their prior export exactly. Output dimensions, 30 fps and 475/213/240 frame counts verified. Protected canonical-host, financial-data and audio-manifest hashes match. Source hashes were rechecked before staging. See the [updated evidence](media/concept-c-observer-evidence.json).

Coverage is encoded stills and adjacent frames, not a new continuous playback/listening assessment. Human normal-speed acceptance is outstanding; this feedback is layout direction, not final-media approval. The previous `7eb9747` CI passed all seven workflows; this revision's CI is reported separately. PR #1 stays draft.

### Follow-up — waist-up corner crop

Justin then requested a still larger protagonist with the lower body outside the screen. Starting from `c072011`, Sam retained the same artwork and acting, scaling the character to 760 source pixels wide in both proofs. The SVG waist at local y=350 meets the actual 1920-pixel frame bottom (`top = 1920 - 350 * width / 360`); legs extend beyond the composition's existing overflow clip. This supersedes the full-body/feet-clearance rule above for the observer preview. No separate bust asset or character redesign is introduced.

Anthropic keeps the lower-left crop and places the unchanged word-fade renderer in a 545-pixel caption region beside him. The financial takeaway is lifted to clear the head throughout its entrance, not just its settled frame; source and preview labels also clear the silhouette. The receipt proof mirrors the crop into the lower-right corner, with its takeaway and fictional disclosure on the left. Default canonical/contact layouts remain unchanged.

Acceptance for this revision: visibly larger face/torso; lower body genuinely offscreen; no head clipping; clear caption, financial-figure and takeaway regions in both corner cases; unchanged narration and identity. The first export exposed a partly hidden takeaway during its entrance; its final position reserves the full motion envelope. Encoded checks include the longest caption (f266), payoff entrance (f408/414/420), all four main story beats, receipt f165 and adjacent blink frames. Re-exported the same three review MP4s and refreshed matched before/after evidence. TypeScript, 20 Anthropic regressions, observer tests and diff checks pass; film and excerpt PCM are unchanged. Dimensions/frame counts remain 432x768, 30 fps, 475/213/240.

This remains a draft for human playback review. Coverage is sampled encoded frames and adjacent frames, not continuous watching/listening; no creative approval or canonical promotion is claimed.

### Follow-up — exact 15% reduction and composition critique

Justin found the presenter blocking content and requested a 15% reduction, followed by a critique through his established preferences. Starting at `bc1b669`, both observer proofs change from 760px to 646px width (760 × 0.85). The corner offset also scales from -150px to -127.5px; the waist remains at the bottom edge through the existing crop formula. Graphics, acting, caption layout and narration are unchanged. Re-rendered all three MP4s; TypeScript, diff checks, protected-source hashes, expected dimensions/frame counts and matching film/excerpt narration PCM pass.

Inspected encoded film f30/150/240/266/370/408/414/420/430 and receipt f165 against the prior export. The smaller face remains readable while giving the graphics and payoff more separation. No new overlap with figures or captions is visible in those samples. This is a sampled composition review, not continuous playback or a claim that the motion matches the references.

**Critique against Justin's stated preferences (recommendations, not creative approval):**

1. Keep this presenter scale for now. It reads as a corner observer and has more breathing room; further resizing would not address the main remaining composition weaknesses.
2. Highest priority: the fixed white caption card still reads like slide/UI furniture. At f150, two small words occupy a large white rectangle. Test an unobtrusive caption treatment that preserves contrast and word fades without masking so much of the grid.
3. Reduce redundant editorial text without removing factual safeguards: f150 repeats the net-loss/cash distinction in the headline, central diagram and italic annotation. The payoff at f430 repeats the same phrase in the graphic and captions. Establish one dominant explanatory graphic while retaining the verbatim captions.
4. Dario's small full-body insert beside the large cropped presenter reads as a separate sticker, not a deliberately framed second character. Revisit his framing only in the relevant explanation; do not make him another oversized foreground presenter or imply he spoke.

No additional style changes were made in this size-only revision. PR #1 remains draft; normal-speed human review is still required.
