---
name: ourbites-production
description: Produce and refine Ourbites business explainer scripts, sourced episode manifests, storyboards, and reusable Remotion animation. Use for Ourbites content production or its human-reviewed pipeline; not generic video tasks.
---

# Ourbites production

## During production

Route Sam's scene jobs to the [Director's narrative review](../ourbites-creative-director/references/narrative-building-blocks.md) before visual planning. Track the promise, discoveries and beat IDs through the existing shot rows, rough cut and final playback. Use `--require-narrative` on the copy compiler at director handoff. Keep the intended story distinct from what a viewer actually understood.

Use the [live production checklist](references/production-checklist.md) in the existing episode handoff. New [episode workspaces](../../scripts/create_episode_workspace.py) include it. Update it shot by shot. Record intended versus visible assets, medium, environment, caption choice, provenance and real review coverage. Leave missing originals or rights blocked and identify the visible fallback. No checklist status constitutes human approval.

Route caption choices to the [Creative Director](../ourbites-creative-director/SKILL.md#direct-captions-with-the-picture) during shot planning, again on the measured read and at export. Use the [caption guide](../../styles/REEL-CAPTIONS.md). Keep the director's decisions in the existing caption-direction.json and link each shot in the live checklist. A spoken stress or detected name is a suggestion. The editor preserves the clock and implements the selected treatment.

For new documentary episodes, follow the [documentary contract](../../styles/OURBITES-HYBRID-EDITORIAL.md#c-editorial-documentary), [read preparation](../../styles/SPOKEN-COPY.md) and [editable delivery](../../styles/FILMCRAFT-EDIT.md). Keep music off unless explicitly selected and cleared. Retain qualified source evidence off screen.

## Music and effects handoff

The Creative Director owns the episode's music/SFX direction and cue sheet. Justin's December5 direction is narration plus selected SFX, with music OFF unless a specific verified trending track is selected and its reuse terms checked. Production must implement the cue-clock-bound mix, duck music beneath speech, preserve narration/caption timing, verify sound provenance and provide the complete audible cut. Viewer must assess intelligibility, taste, sync, fades and tails at 1×. Do not silently deliver narration-only media as a completed sound pass; intentional silence needs an explicit editorial reason. An original procedural review bed is a candidate until listened to, not an accepted channel soundtrack. See `episodes/002/audio-cues.md` and `scripts/build_sound_design.py` for the current implemented pass.

## Visual handoff

After the current research/script, invoke the Creative Director skill to author [validated animation tickets](../ourbites-creative-director/references/animation-tickets.md) under the [canonical visual contract](../../styles/OURBITES-HYBRID-EDITORIAL.md). Run the validator before handing tickets to motion/Codex, and give the same ticket to the viewer. This is a documented agent workflow, not an automated director/downloader; executable orchestration belongs to issue43.

## Start with the existing project

Use the active checkout and its episode workspace.
Read its `SOP.md`, `WORKFLOW.md`, and current episode manifest before changing production work. If moved, locate the project rather than scaffold a duplicate. Preserve existing user edits.

Brand: **Ourbites**. Promise: bite-sized explanations of business. Explain one business move, its mechanism, and why it matters to a beginner. Use clear language and original reasoning. Avoid generic news recaps and investment predictions.

## Voice and engagement

- Write one thought per spoken sentence; avoid packing multiple explanations into a long sentence. Keep necessary technical vocabulary and exact financial meaning. Use blank lines to mark natural beat boundaries. Generate through `scripts/generate_lead_voice.py`: the M1 selected preset limits complete-sentence sections to 28 words, defaults to one sentence per section and neutral delivery, joins raw sections with a controlled pause, then applies the preset processing once. The November 30 natural-processing candidate retains the chosen speed without a denoiser or pitch shift; likeness requires listening approval. Use `--dry-run` to inspect boundaries before synthesis. Scene emotion is opt-in. Review the final WAV for robotic drift, numbers, endings and joins, and align captions to that exact processed file. A successful generation is not listening approval.

Justin wants playful, engaging explanations with slight banter. Use a curious, lightly cheeky host with dry observations and expressive reactions. Treat the viewer as smart but new to the subject.

- Open with a concrete puzzle or consequence, then pay it off. Humor should help the explanation move forward.
- Aim for one or two short comic beats in a minute as a starting point, not a quota. A raised eyebrow or visual reaction can replace extra dialogue.
- Direct jokes at business jargon, hype, or the absurdity of a situation; never mock viewers for not understanding. Avoid invented motives, factual exaggeration, forced slang and constant sarcasm.
- Keep uncertainty and numerical explanations clear. Do not put a punchline over the key calculation or imply a possible deal is confirmed.
- Example tone: "Same shares. Smaller percentage. Rude." Follow it with the explanation of why a lower percentage does not automatically mean lost value.
- Read the script aloud. Cut any joke that delays the answer, requires explanation, or sounds like a presenter trying too hard. Playfulness is a voice preference, not a promise of retention.

## Produce one reviewable episode

1. Find a primary source for the actual event. Record URL, publisher, precise locator, and real check time. Corroborate disputed interpretations. Never change freshness timestamps without checking evidence.
2. Separate facts, illustrative scenarios, and analysis in the manifest. Avoid implying an explored transaction is an agreed or completed deal. Keep example numbers visibly labeled as examples.
3. Draft a 45–60 second story: question, confirmed event, concrete mechanism, consequence, takeaway. Target 120–145 words initially; final timing follows actual narration.
4. Reuse the manifest shape in `examples/merger.json`; keep draft true until human review. Add a shot plan explaining what changes on screen and what it teaches. Do not confuse written direction with implemented animation.
5. Run `python pipeline.py validate <manifest>` and `python pipeline.py review <manifest> --out <review.md>`. Resolve errors; surface source warnings honestly. The validator checks structure, not semantic truth.
6. Use official Remotion skills for rendering implementation. Use frame-driven motion, modular SVG characters and reusable diagrams. Avoid generated video for routine scenes. Use image generation for concept exploration or occasional assets, with prompts saved.
7. Human editorial review precedes production lock. Create narration, align captions to its real word timings, then retime scenes. Check mobile readability, mathematical proportions, audio, rights and visual implications.
8. Preserve the human final-media gate. Never fabricate Justin's approval, auto-approve your output, or upload without authorization. Manifest/media changes invalidate previous receipts.

## Sustainable defaults

- One recognizable character, fixed palette, limited gestures; provisional hybrid direction until Justin chooses.
- Characters demonstrate the business mechanism through actions, props and reactions. Use charts when a scene cannot communicate a precise relationship clearly. Avoid a small mascot beside a large slide.
- For each character-led beat specify actor, action, prop, visible change and takeaway. Keep faces readable on mobile; connect scenes through a prop handoff, motivated camera move or character action. Reuse fixed character geometry and interpolate gestures.
- Keep subtitles separate from titles and diagrams. Limit simultaneous reading demands.
- Record hands-on minutes, rendering time, cost and correction count per episode. Repeat on three topics before building a scheduler or bulk generator.
- State what actually exists: concept, script, storyboard, narrated draft, or reviewed master. Skills guide execution; they are not a production pipeline by themselves.

## News-first but mechanism-led editorial system (2026-10-27)

Read [research/COMPETITOR-FORMATS.md](../../research/COMPETITOR-FORMATS.md) and [research/VISUAL-EVIDENCE.md](../../research/VISUAL-EVIDENCE.md) for any news-led episode or production using third-party media. The channel remains **Ourbites**, *Bite-sized explanations of business*. Working positioning: *the business behind the headline*. Use a dated event (IPO, earnings, acquisition, financing, strategic decision) as a hook **only if** the video teaches an economic mechanism, reveals incentives or resolves a substantive question beyond the news recap. Show a credible counterpoint/unknown. Where material depth cannot fit into a Short, propose a separate 4–8 minute companion rather than remove essential nuance.

For scene planning, research genuine, source-attributed photos, video clips, historical records, product demonstrations and on-the-record footage alongside primary documents. Label candidates **unreviewed** until factual provenance and reuse permission/license or a specific exception analysis have been reviewed by a human. Do not treat public access, credit, short duration, or 'educational' purpose as automatic permission. A photo/video is not evidence of a different event merely because it depicts the same company. Never create fake archival footage or depict speculative scenarios as real.

For each planned real media shot, record claim IDs, source URL, event date, creator/publisher, exact timestamp/page, proposed use, rights/attribution notes, local hash for final file, and fallback original diagram. Prefer authentic context mixed with Remotion-coded charts, labels and financial relationships; not endless generic AI B-roll. Remotion timing and licensing checks remain manual. If evidence or rights cannot be established, use the fallback and disclose limitations. No new automation may bypass editorial/final review gates.

Competitor channel view counts do **not** reveal retention or a hidden AI workflow. Use public video breakdowns as hypotheses; validate hooks and narrative design only against Ourbites's own Studio audience-retention and Shorts stayed-to-watch reports. Keep creative variety; avoid turning the editorial five-beat outline into a formulaic mass-upload factory.

## Executable visual research step

The metadata-only MVP lives at `asset_research.py`. For pilot 001, run `python asset_research.py build --episode examples/merger-v2.json --plan examples/merger-media-plan.json --out out/media-research/001`. Online Commons metadata search is optional with `--commons --limit 3`. Read `shot-list.md`, independently verify each source and license, and plan specific Remotion shots. Keep unreviewed/unverified candidate media out of final renders. `asset_research.py check` checks manually selected asset fields but **does not grant copyright clearance**. No automatic video search, download or media assembly has been implemented. See `auditions/VOICE-SHORTLIST.md` for committed TTS tests; do not pick a final voice without listening to uncommitted WAVs.

## Canonical Ourbites character layer

Read [research/CHARACTER-ASSETS.md](../../research/CHARACTER-ASSETS.md) and the two profiles [protagonist](../../characters/protagonist/profile.json) and [Dario example](../../characters/dario-amodei/profile.json) before writing a character-heavy shot plan. **Ourbites videos must have the same recurring fictional protagonist**, currently represented by a **provisional hybrid SVG**: a round cream face, navy hair tuft and brows, teal torso, thin ink limbs, mild skeptical humor. Reuse [src/OurbitesHost.tsx](../../src/OurbitesHost.tsx) and its five poses; no new host concept is silently declared canonical or approved.

Set character_cast.protagonist to null for subject-led documentaries. Record any separately directed cast and permission checks.

## Illustrated 2D animation style (user direction; PR #2 clarification 2026-10-28)

Read [research/SCENIC-ANIMATION-STYLE.md](../../research/SCENIC-ANIMATION-STYLE.md). Justin likes the accessible **animation STYLE** of science "what-if" explainers, but Ourbites remains a news-and-business explanation channel. **Do not require physical simulation, event→consequence plotting, multiple settings, forced interactions or a specific number of cuts.** Preserve the hybrid cream/navy/teal identity and stable character proportions.

For every shot, choose the visual treatment that best clarifies its fact or idea: a coherent illustrated place, a character interaction, a focused document, or an exact financial graphic. Where a setting is used, keep background elements in a genuinely recessed plane, with consistent perspective, foreground silhouettes, leg/foot grounding, no clutter over names/caveats/captions, and predictable layout under zoom. Pose, camera, ambient movement and object reactions should be **purposeful options**, never quotas.

Use reusable original SVG environment layers, modest parallax where useful, and selectively animated actors and props. Avoid random background movement, cheap depth illusions, unnecessary noise, or claiming a cartoon shows actual historical footage. Review actual rendered frames at mobile resolution, including the whole zoom range. Human likeness, sourcing and final-media rights gates remain independent.

**Feedback scope:** this is one separate visual-style pilot and PR-specific correction, not renewed authorization for unlimited protagonist-design changes. Code/test success alone does not prove viewer retention or visual signoff.

## Optional low-poly visual influence, not a 3D conversion (2026-10-28)

Read [styles/OURBITES-HYBRID-2.5D.md](../../styles/OURBITES-HYBRID-2.5D.md) before experimenting with faceted illustration. Justin clarified that **low-poly animation is his reference**, but he does **not** want a fully low-poly channel. Preserve the **hybrid 2D host and facial identity**. Borrow a limited number of flat-shaded polygonal planes for office furniture, skyline buildings or technical machinery, using the existing cream/navy/teal/orange palette. **Do not** add mandatory physics, event simulation, polygonized faces, camera spins or a Three.js dependency. Financial charts remain flat and legible. Judge each optional facet at 432×768; if it's just visual noise, omit it. This is art direction subject to human approval, not a proven retention technique.

## Unified hybrid-editorial animation (human direction 2026-10-29)

**First consult [the revised editorial-first Ourbites style](../../styles/OURBITES-HYBRID-EDITORIAL.md)**. The 2026-11-01 human correction establishes the user's reference reel as the primary graphic/motion language; the unchanged recurring hybrid host, scenic rooms and paper props are **supporting choices**, not a compulsory room/world in every shot. Use intentional kinetic type, original graphics, real evidence where cleared, distinct pace/easing per element and visual match transitions rather than generic enlarged cards. The user explicitly rejected the isolated document/magnifier previews as too PowerPoint-like; do not call their technically passing source an approved style. The [ourbites-paper-collage skill](../ourbites-paper-collage/SKILL.md) supplies visual authoring recipes; [ourbites-motion](../ourbites-motion/SKILL.md) supplies reusable Remotion primitives and validation. Use coherent story action, not mandatory scenes/effects; high-quality synthetic style prototype must receive actual human playback approval before library abstraction. Preserve approved FW-06, cast, original narration and all publishing gates.

## Word-synchronized captions and selective identity styling (2026-11-01)

New narrated work must align the *final* source narration audio at word level; one brief opacity/position fade per spoken word (not full-sentence entrances). Use a neutral preview, then run `python scripts/build_captions.py <clock.json> --require-direction` with the director's completed plan before production. Pass the compiled direction to CaptionGraphic or the FilmCraft caption renderer. Check the actual moving picture with sound after assembly. Real company logos must be versioned, rights-reviewed local assets; use a typographic fallback otherwise. Existing Anthropic phrase-based cues are **not word-aligned** and cannot be relabeled or guessed. `sourceTimeSeconds=frame/fps*playbackSpeed` for the established 1.1× narration. Synthetic caption fixture is visual/test data only. Minor decorative offsets/patterns may be seeded by stable episode ID; never randomize claims, caption timings or character identity. No claim of better retention until measured.

## Optional editorial paper-collage motion (new human reference, 2026-10-28)

Justin supplied a ~9.7-second Instagram reel recording showing **digital paper-cutout / mixed-media editorial motion graphics**: layered evidence cards, a moving magnifier, torn-edge paper reveal, an envelope, red draw-on emphasis, kinetic type and a six-step checklist. He explicitly clarified **this does not need to be 3D**. The canonical shot-treatment and transition specification is [styles/OURBITES-EDITORIAL-PAPER-MOTION.md](../../styles/OURBITES-EDITORIAL-PAPER-MOTION.md); for implementation use [ourbites-motion](../ourbites-motion/SKILL.md).

Use `scenic`, `editorial-paper` or `precise-data` **per beat according to clarity**, optionally mixing treatments in one episode. The channel's host/palette remains unchanged, as do current narration, captions, source/factual gates and final-media approval. A paper graphic is an authored illustration, not genuine scanned footage by default. **Do not** recreate the reference reel or use its textures, logos or art without rights clearance.

In the shot plan, name the **focal object, visual change, reading goal and intended transition into the next beat**. Prefer a document-to-highlight-to-explanation transition or a meaningful shared object handoff to decorative animation. Transitions must have eased continuity, avoid visual jump/caption collisions and use explicit anchors when sharing objects across shots. Add timing only after real voice timings are known; stock `TransitionSeries` overlap changes composition duration. Avoid arbitrary zooms, bounce, cut quotas or adding a paper board to every shot.

**Status/feedback scope:** this document records a new visual-motion *direction*, not finished components, a final character redesign or a reset of the existing 3/3 viewer subjective-revision cap. FW-07 owns motion/prop primitives and anchors; FW-08 owns configurable scene choreography and transitions. Follow roadmap ownership and obtain genuine 432×768 evidence before calling an implementation verified.

For authoring editorial-paper scenes, route to [ourbites-paper-collage](../ourbites-paper-collage/SKILL.md). Choose the visual recipe from the reading goal; do not treat a demonstration clip as a required episode template.


## Phone-scale text and presenter · November 30 feedback

Use one narration-caption layer rather than upper headlines plus lower explanatory sentences. Shared caption grouping defaults to about 24 characters per line, preserving words, numbers, measured times and authored beat breaks. Use an 864px maximum box and 80px caption type on a 1080px canvas; prefer one line, allowing an exceptional long word or physical overflow to wrap. Keep source/period evidence separate. For M1, the enlarged lower-right host reacts to key reveals and returns gaze to the viewer; it never operates the graphics. Caption timing from local ASR remains unreviewed until checked by listening, and audio/profile changes require alignment against the new processed WAV.

## Source placement and supplied backgrounds · November 30 correction

Latest December5 direction: do not show source/licence-credit footers under assets or graphics. Put full citations/attribution in the accompanying export credits and MP4 metadata. Keep reporting-period context inside the relevant data graphic when it defines the figures. Reuse the six supplied `public/ourbites-grids` assets through `EditorialGrid`, choosing color by scene meaning, and the existing shared scene palette. Do not replace these with an invented faint grid or hide the lower background under a large cream panel. Background restoration does not by itself satisfy the reference motion/depth standard.


## Real-life asset framing · December 3 direction

Treat sourced photos/video as edited editorial assets: use `EditorialMediaFrame` for a soft rounded mask, light border and subtle shadow, with the shot-owned crop/reveal inside it; full credits accompany the export off screen. Preserve image integrity, context labels and source provenance; this is a reusable presentation treatment, not permission to fabricate or obscure evidence. Check actual encoded corners and reveal states before marking inclusion complete.


December5 clarification: real-life assets may also be edited into background-removed foreground cutouts with natural soft alpha edges and subtle shadows, rather than boxed photos. Record the original source/licence and editing method, preserve identity/context and flag generative edits for likeness review. Keep the supplied checkered rear plane continuously visible at useful opacity, including lower frame; blend colour changes gradually on a continuous clock rather than resetting/cutting the whole background at each foreground shot.


## Latest owner direction · December5 audio and asset relevance

Music stays OFF unless a specific verified trending track is selected with appropriate reuse terms. Do not substitute the procedural bed or flag intentional music-off as a missed stage. Keep narration/relevant effects and record the choice. Remove on-screen source/licence-credit footers under assets/graphics; carry full attribution, source links and edit notes in accompanying export credits and MP4 metadata. Keep essential factual periods/cash/illustrative qualifiers. Every image/cutout must explain the current spoken idea: remove unmotivated inserts rather than adding them merely because available. Current M1 handshake image and closing cutout are retired/rejected; do not restore without new direction.
