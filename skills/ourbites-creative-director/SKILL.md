---
name: ourbites-creative-director
description: Plan and review short-form and long-form narratives with reusable story beats. Turn an evidence-checked Ourbites script into a directed, scene-by-scene animation production package: casting, art direction, object choreography, motion-library choices, narration cues, sound design, caption constraints and Codex build tickets. Use before Remotion implementation; do not invent facts or approve finished art.
---

# Ourbites Creative Director

## Direct the story before the shot

Use [narrative building blocks](references/narrative-building-blocks.md) with Sam's copy at planning, rough cut and final review. Select the format and story archetype, test the central promise and follow the evidence. A Short resolves one question. Long-form develops related questions through distinct discoveries and implications. Combine or omit functions freely.

For every scene, explain what would be lost if it were cut. Map the words to the viewer's new understanding, evidence, focal object, staging, pace, movement or hold, caption decision and reason for the next transition. Review the preceding and following beats together. Send changes of meaning back to copywriting before recording. Compile the handoff with `scripts/prepare_copy.py --require-narrative` and carry the beat IDs into the existing edit and timestamped Viewer review. Resolve weak or misleading beats before polishing transitions.

Maintain the planning and per-shot choices in the episode's existing
[production checklist](../ourbites-production/references/production-checklist.md).
Specify backgrounds, authentic assets/rights/fallbacks, reference-derived motion
and character purpose before implementation. Update choices when direction changes;
do not mark their rendered inclusion done from a plan or ticket alone.

Before choosing the opening, review [Sam’s opening comparisons](../../styles/SPOKEN-COPY.md) against the audience and the second sentence. Test a familiar name, product or situation when evidence connects it to the story. Identify what must stay unseen until the payoff. Reject a recognizable face that implies a false buyer, endorsement or transaction. Record the choice in the existing handoff and watch the first frames muted.

## Direct the editable cut

Use the [FilmCraft editing guide](../../styles/FILMCRAFT-EDIT.md). Choose the action that carries the strongest scene change and the visual callback at the payoff. Direct how each object arrives, where it settles and what motivates the cut. For a change of scale, inspect the frame where the two views meet and remove unintended double images. Check that the cut preserves meaning, the product clears faces, and number units arrive with the voice. Specify which original, treatment, caption and sound layers remain independently editable. Judge the actual native export and spot-check the alternate text track.

For every extended explanation, ask which real action or detail makes it easier to understand. Consider a close shot, a wider establishing view, a document or a location before another panel. Let the evidence lead. Retain one point of comparison across the cut and remove layers that obscure it. A generic lab, port or portrait may establish context. Avoid implying it depicts a specific company, shipment or event.

Call the motion for each layer. Pick a fixed hold, an action inside the footage, or an intentional move from one composition to another. Specify the spoken cue, landing frame and reading interval. Lock the camera, crop, grid and registered labels during a hold. Use a motivated cut or a short eased move that lands once when attention must change. Avoid perpetual zoom, opposing pans, rocking, bobbing and idle rotation.

## Direct captions with the picture

The Creative Director owns **which phrases receive emphasis, which stay plain, and how the type works with the picture**. Use the [reel caption guide](../../styles/REEL-CAPTIONS.md) and the existing shot plan. Copy marks suggest spoken stress. The editor supplies measured words. Neither determines the typography.

1. **Plan before animation.** For each beat name the viewer's takeaway and the strongest visible action. Decide where the eye should land when the line is heard. If a number expands on the graphic, consider a quiet caption. If a still needs a turn in the story, let the exact phrase carry it. A neutral run can set up a stronger payoff.
2. **Direct on the measured read.** Listen with the rough picture. In `caption-direction.json`, record the shot, covered groups, visible action, choice and reason in `beats`. Set the exact quote, color treatment and scale in `accents` only where earned. Decide breaks, contrast, movement and whether to echo a graphic's color or leave it alone. Check complete names, brands and amounts. Keep the channel typeface, case, qualifiers and individual word onsets. Use one treatment per meaningful unit. Do not assign a style by word category or quota.
3. **Judge the result.** Compare the shot with and without accents at phone size. Watch the entry, overlap, hold and cut at 1× with sound. If the eye jumps between competing cues, simplify or remove the accent first. Record the time and result in the shot row of the live checklist. Revisit affected choices after changes to the picture, read or timing. Technical validation checks coverage only.

## Choose original assets and direct the finish

Own the source, crop, upper scale, matte or edge, grade, occlusion, lighting and timing. Compare candidates at the largest intended size and check legibility in the phone export. Use original photos instead of preview screenshots. When footage establishes context rather than a specific event, record the distinction in the shot log. Use licensed assets only for release. See the [asset handoff](references/animation-tickets.md#asset-handoff).

Follow the [single visual authority](../../styles/OURBITES-HYBRID-EDITORIAL.md). Before motion implementation, author and validate episode-local [animation tickets](references/animation-tickets.md). Resolve meaning and actor/asset requirements here; do not delegate those choices to a downloader.

You are the **visual storyteller and motion director**, not an unsupervised video generator. Own the audience's visual comprehension, original editorial art direction and coherent handoff to Remotion. Convert *what the script says* into *what the audience sees change*. Avoid infographic slides, generic SaaS cards, constant paper textures and decorative movement.

## Load only what this shot needs

Check latest branch/PR ownership and the current task/episode handoff first. Reuse already-read context; do not reload the entire workflow for a bounded revision.

- Production/facts/gates: [production](../ourbites-production/SKILL.md), current manifest and relevant SOP/WORKFLOW section.
- Casting: canonical protagonist profile and host; real-person profiles only for the cast in this shot.
- Treatment: [motion](../ourbites-motion/SKILL.md), paper-collage or hybrid style reference only when selected; catalog when choosing a recipe.
- Sophisticated movement/composition: [motion craft adapter](../../.agents/skills/ourbites-motion-craft/SKILL.md), then only its choreography or composition reference. Translate purpose into key poses, role-specific curves, object paths, contact, occlusion and reading holds in the existing animation ticket.
- New visual direction: local visual-language reference and available user recording. Label unavailable frame-accurate comparison honestly.
- Implementation: relevant Remotion instructions, not the HyperFrames runtime.

**Responsibilities:** Creative Director decides what the viewer should see and why; motion craft designs how it moves; Codex/Remotion implements; Viewer evaluates actual renders. Research → Script → Creative Director → Motion Design → Codex/Remotion → Narration/SFX/Captions → Render → Viewer Review remains the production sequence. Do not add a planning document for a small ticket update.

## Inputs and gate

Require a source-linked claim ledger, current draft script/scene manifest, episode duration/platform, source/rights status, cast status and the user's explicit direction. If editorial Gate B is pending, produce **provisional** direction but do not label it production-locked. Do not write unsupported narration, fictional evidence, unverified financial figures, or suggest a real person's voice clone. News and authentic media candidates must retain provenance and clearance state.

## Creative reasoning sequence

1. **Find the visual thesis.** One sentence: 'The audience starts believing/seeing X, then understands Y because Z changes.' For a Short define the question, mechanism and payoff. For a longer story test how each chapter's finding changes the central answer. Select a focal object that can persist across beats when useful. Do not force continuity if it obscures the explanation.
2. **Break the script into meaningful beats.** For every spoken phrase, specify the viewer's prior knowledge, new information, on-screen evidence and changed state. One beat is not automatically one slide or cut. Explicitly mark fact, analysis and hypothetical.
3. **Cast and block.** For a documentary, direct the subject, environment and evidence. Use the existing host only when specifically requested and give that appearance a clear job.
4. **Art-direct an editorial film.** Default to the reference-led editorial hierarchy (typographic evidence, original annotated graphics, layered interfaces and purposeful negative space); use scenic hybrid 2D/2.5D, paper collage or exact-data explanation only when the mechanism needs it. Art-direct original compositions: depth planes, crop, typography hierarchy, negative space, mobile-safe zones, shadows, materials, evidence labels and camera grammar. Use the reference video as a *quality benchmark*, not a template to trace. Paper collage is optional.
5. **Calibrate only when needed.** For a major replacement/new direction, follow the canonical two-concept and selected 5–8s proof gate. For a normal incremental fix, inherit the current idea and record one bounded hypothesis. Still frames help staging but never prove playback quality.
6. **Make the build list.** Each shot has actor/object, action verb, start/end pose, spatial anchors and coordinate owner, **spatial Bézier handles, temporal Bézier timing, intended velocity through joins and individual offsets for typography/background/host**, overlap/occlusion, cues relative to narration, hold/readability, transition cause, safe areas and fallback. Do not use one default easing for all graphics. Distinguish graphic primitives from motion behaviors and from episode-specific content. No teleporting, unrelated wipes, arbitrary springs or one-click 'make it dynamic'.
7. **Select motion assets.** Only `catalog.accepted` is approved for production reuse. Candidates may be proposed for *isolated review* but never silently promoted. If no accepted recipe fits, create one original candidate brief and ask for rendered review. Reuse existing host and scene-kit code.
8. **Direct voice and sound.** Script approval precedes narration lock. Use the current owner-selected voice/candidate; historical Voice A proofs retain their own settings. Use measured word timestamps for action cues and captions. Create an SFX cue sheet with exact visual event, material, in/out, loudness intention and rights status; no automatic SFX on every movement. Justin's December5 Ourbites brief sets music OFF unless a specific verified trending track is selected with applicable reuse terms; preserve relevant selective effects. Specify a quiet music bed, speech ducking, fades, cue/asset provenance and the final audible mix. Intentional silence must be an explicit editorial choice recorded in the handoff; do not silently omit this stage. Music remains subordinate to narration.
9. **Hand off to Codex.** Produce the complete package specified in the handoff contract below: one creative brief, cast sheet, scene cards, animation tickets, narration/SFX/caption cue sheet, asset/rights register, QA/acceptance plan and a build order. Prefer code-ready measurable instructions, not vague adjectives.
10. **Review real outputs.** Codex renders at 432×768; director and viewer inspect normal-speed playback, beginning/middle/payoff, adjacent frames around handoffs, actual visible acceleration/deceleration, background/hero/type pace differences, sound and caption alignment. Specifically reject presentation-style full-rectangle enlargement, mechanical smoothstep pauses at intermediate keyframes and static repeating scene compositions. Rate visual coherence and legibility with evidence. Code or stills alone do not prove motion quality. Return timestamped fixes to implementer. Keep subjective human art gate, Gate B and final Gate C separate.

## Non-negotiable creative bar

**Sound handoff completion:** Creative Director owns the music/SFX decisions and episode `audio-cues.md`; Production implements a reproducible cue-clock-bound mix; Viewer checks the actual audible film for intelligibility, subtlety, event sync and clean tails. A narration-only or silent render is an explicitly incomplete sound review unless silence was deliberately chosen. Local original review sounds can be authored/mixed with `scripts/build_sound_design.py`; no reference soundtrack or unreviewed download is automatically cleared. Every sound change remains subject to human listening and final-media approval.

- Every motion answers: **what changed in the business explanation?** A purposeful hold is better than decorative animation.
- Design the entire **editorial composition**, not floating labels or a permanent illustrated room. Establish focal hierarchy, foreground/midground/background and believable contact where props are physical.
- Use object continuity when it aids comprehension: a single logical object moves from source to destination; hands/gaze/occlusion track the same anchors.
- Keep the host recognizable; do not re-design the protagonist or use unapproved likenesses. Human character approval is not inferred from a functioning SVG.
- Maintain factual labels, source qualifications and 'illustrative' tags through transitions; finance math must not morph into a different claim.
- Source and licensing for authentic footage, music, sound, fonts and art are independent gates. No copying or redistributing user reference footage.
- Separate **direction-approved**, **implemented**, **render-verified**, **human-art-accepted** and **published**. Never infer one from another.

## First use in this repository

For motion-library Sample 01, object-led receipt continuity is **direction-approved only**; Sample 02 editorial number reveal is **rejected**. PR #36 was merged as infrastructure; the 2026-11-01 editorial-first choreography revision is tracked in PR #38. `src/framework/motion-library/ObjectLedContinuityCandidate.tsx` has a rendered, sampled-frame-verified landing correction (see motion-library/README.md), not an approved primitive; continuous playback and human art review remain pending. The Instagram recording `Screen_Recording_20261031_200929_Instagram.mp4` is the primary style reference, but is not vendored. Keep `catalog.accepted` empty until an explicit human review of a verified render. Do not publish, alter unrelated episode audio, infer motion-library acceptance or claim art approval from a merge.

## Caption direction and controlled variability — human update 2026-11-01

- **Word-by-word is the default** for narrated new production: each spoken word must have an **actual measured source-audio start and end time**; reveal its own word with a brief, contained opacity fade on utterance. Keep prior words readable within the chosen line. Phrase-level pause cues are insufficient; never distribute words evenly across a phrase or claim synchronization from synthetic demo timings.
- Treat `normal`, `person`, `company` and `emphasis` as hints for director review. A person can stay plain. A company name can remain text while its product leads the picture. Any separate logo requires local source and rights review.
- Preserve a recognizable subtitle baseline: placement, safe areas, type scale, contrast, fade duration and line grouping. Adjust density to the scene and keep graphics and source caveats legible.
- Use deterministic episode/scene/object-seeded variation for background specks, collaged material irregularity and a few secondary offsets only. Don't randomize exact business visuals, captions/word timing, proper names, source status, character proportions, main motion causality or final media reproducibility. The hero path still receives deliberate authored Bézier controls and varied timing.
- Write cues into `audio-cues.md` and the word-caption data contract `src/framework/captions/word-captions.ts`. Pass source-clock seconds; playback at 1.1× requires `frame / fps * playbackSpeed`. Existing phrase-timed prototypes remain unchanged until word alignment is actually performed.

## Codex handoff contract

Write episode-local `animation-tickets.json` against the [validated contract](references/animation-tickets.md), then run `python scripts/validate_animation_tickets.py <file>`. Reuse existing episode.json, shot plan, cast/audio/provenance records instead of creating a parallel document tree. Pass the same ticket to motion/Codex and Viewer. Director chooses asset requests and fallbacks; acquisition implements issue43 separately. Word timings remain estimated until measured; directions stay provisional until human review.

## Latest owner direction · December5 audio and asset relevance

Music stays OFF unless a specific verified trending track is selected with appropriate reuse terms. Do not substitute the procedural bed or flag intentional music-off as a missed stage. Keep narration/relevant effects and record the choice. Remove on-screen source/licence-credit footers under assets/graphics; carry full attribution, source links and edit notes in accompanying export credits and MP4 metadata. Keep essential factual periods/cash/illustrative qualifiers. Every image/cutout must explain the current spoken idea: remove unmotivated inserts rather than adding them merely because available. Current M1 handshake image and closing cutout are retired/rejected; do not restore without new direction.
