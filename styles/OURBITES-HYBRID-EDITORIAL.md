# Ourbites editorial-first visual contract

Current authority, 2026-11-04. Other skills link here; historical review records do not override it. Reference influence is approximately **90% motion/editing grammar, 10% recognizable Ourbites identity**, a qualitative direction, never a frame quota or permission to copy artwork. Small improvements must accumulate in the same working system.

## C editorial documentary

Default to the narrator and the subject. A recurring presenter is optional. This section governs new documentaries. Earlier illustrated and host-specific guidance applies only to those formats.

### Editing inside a sentence

Start with what the viewer should recognize when the sentence ends. Identify the smallest change that would get them there. For each important shift write a short instruction in the existing shot ticket. Name the spoken landmark, what stays recognizable, what changes, the crossing to protect and the last useful frame. A good direction can be as short as “Keep the buyers visible. Bring in the actual product on bought. Clear space for the amount before it is said.”

1. **Choose the evidence.** Look for the person, identifiable place, exact product, action or primary document. A contemporary photograph may identify a brand without documenting a historical event. Distinguish those jobs in credits. Reject a generic clip if it would make equal sense in another story.
2. **Choose the boundary.** Preserve the scene for activity and the document for proof. Isolate an object when its surroundings are irrelevant, its contour matters, or it must travel between places. Keep faces as still photographs in this treatment. A still can enter on a straight cut. For a real event, prefer actual footage when it shows the decisive action.
3. **Compose for the next fact.** Block the landing before the entrance. Leave space where the next object will arrive. Decide what should pass in front and what may disappear. A meaningful overlap can convey ownership or scale. Keep faces, identifying details, captions and figures legible along the entire path.
4. **Give the layers separate clocks.** Link important entries to measured words. Lead with context when helpful. Do not lead with an unspoken answer. Choose a quick accent for a consequence, a slower move to establish a place, or a hold when the viewer is already reading. No minimum number of assets, transitions or moves.
5. **Compare on identical audio.** Watch a representative passage at 1×. Without reading subtitles, name the subject, change and outcome. Step across occlusions, the first legible frame of each figure, and the next cut. Inspect the final encode again after revisions. Recheck even if all component tests are green.

### Environments

Use the environment as a continuous place for successive actions. Set place, light, action, handoff and distinct background, middle and foreground planes in version 2 tickets. Hold a recognisable detail across cuts. Keep the grid registered across cuts. Hold it still by default. A motivated scene move may carry the grid with it, then settle before the reading interval. Use a single readable crop for moving archive and choose a period frame only when it clarifies context. Keep transitions clear of the subtitle band.

### Documentary mix

Plan running time with [the mix](documentary-mix.json). Assign one lead per interval. Measure it with the actual frame count and report secondary generated layers separately. The mix guides sourcing. Do not pad footage to hit a percentage. Real events require traceable evidence. A photographic illustration can explain a hypothetical example if the source log distinguishes it from evidence.

### Editable captions

Follow [director-led caption choices](REEL-CAPTIONS.md), [voice preparation](SPOKEN-COPY.md) and [editable delivery](FILMCRAFT-EDIT.md). Retain source records off screen. Do not reveal an amount, unit or comparison before the spoken cue. Watch the full export at phone scale with sound and inspect adjacent frames around changes. Reopen changed rows in the live checklist.

## What the viewer sees

Choose a recognizable hero object and show what changes, why, and what the viewer learns. Typography supports the focal action; narration/captions carry sentences. Editorial-first storytelling is the channel default. Paper collage, scenic/hybrid environments, 2.5D and restrained low-poly surfaces are optional tools. No mandatory room, paper folio, simulation, multiple locations or constant movement.

Preserve the cream/navy/teal host's identity and original shared geometry. **Current Anthropic lineage:** keep its established screen-space anchor across shots; animate gaze, pose and useful contact. **Other episode plans:** specify a consistent anchor by default; a motivated close-up may omit the host briefly with a ticketed reason and a meaningful return. This is an episode direction choice, not permission to alter Anthropic or redesign the character. Dario is a silent supporting illustration where relevant; depiction approval remains separate.

## Director → motion → Remotion

Before implementation, write episode-local animation-tickets.json using the [ticket contract](../skills/ourbites-creative-director/references/animation-tickets.md). Director owns the observable event and meaning, hero start/end states, framing/depth, contact/occlusion, asset need, narration cue, readable hold and transition rationale. Motion design owns separate spatial paths and temporal curves, anticipation/settle, offsets and velocity at joins. Codex implements those decisions using existing deterministic Remotion components. Viewer reviews actual output against the ticket and prior media. This routing is an agent workflow; executable director invocation/downloads belong to issue43.

Use shallow depth and intentional foreground/midground/background occlusion. Hand/prop contact shares one anchor and transform; camera ownership is explicit. Preserve velocity through a continuous path unless a stop is intentional. Vary hero, camera, type and supporting-object timing according to purpose. A clean cut is valid when it clarifies a new thought; do not manufacture continuous physical action for every transition.

Keep captions and factual caveats in protected screen-space regions. Word fades follow actual narration; phrase-derived timings stay explicitly provisional. Preserve am_puck Voice A at original pitch and 1.1x playback. Keep claims, figures, assets, shot coordinates and timings episode-owned. Use authentic local assets only with appropriate rights evidence; otherwise record an original fallback. Do not invent brand marks, cash implications or full financial reconciliation.

## Fails even when code is correct

- Repeated floating cards or full-frame rectangle growth used as default transitions.
- A decorative magnifier, stationery detail or camera drift hiding a static information board.
- Generic wipes, identical easing on every track, arbitrary bounces or stopping at every path waypoint.
- Props teleporting, hands missing their grip, background and foreground sharing transforms without depth.
- Numerals/headlines replacing the actual mechanism; tiny actors beside long paper-reading holds.
- Removing a stronger existing shot (especially the V2 fire) to make a new draft look different.

## Roadmap-sized delivery overrides micro-polish

Follow the [current outcome roadmap](../ROADMAP.md). A milestone such as **M1: one complete, cohesive narrated Short** authorizes a coordinated *full-sequence* art/editing pass. A standalone 5–8-second proof is allowed to calibrate a risky interaction, **not** to close a milestone or trigger another endless micro-PR. Bundle necessary shot, motion, composition, voice and caption changes into an integrated deliverable. Protect source accuracy and approval gates. Preserve isolated technical fixes as internal commits unless they independently block delivery.

When the goal is whole-video quality, judge **overall pacing, continuity, narrative clarity, character usefulness and payoff** at 1x alongside the previous video. Do not spend review cycles on jacket seams, background embellishments, tiny arm-curve refinements or new library abstractions unless an observed defect materially hurts that full story.

## Cumulative review and calibration

Inherit the current candidate/approved base; identify the dominant viewer-facing limitation and a coherent milestone-sized improvement direction. Smaller bounded hypotheses are implementation details within that direction. Record preserve/improve/replace and compare previous/new media at 1x, phone size, plus adjacent action-boundary frames. Give timestamped observations for opening impact, object action, transitions/framing, reading hierarchy and acting/assets; label technical fix, modest polish or substantial revision. Disclose still-only, missing reference and listening gaps. Tests do not measure taste or retention.

For a **major new direction or replaced weak scene**, propose two different low-cost concepts for the same takeaway (or explain why only one is credible). Select one with a reason and use a **5–8s, 432×768** proof only when necessary to de-risk its motion; the accepted milestone deliverable must still be a **complete, narrated video**. Compare it with the original editorial reel and train/ticket benchmark where accessible. A normal incremental fix inherits the current idea and does not require two new concepts.

Human playback/art acceptance precedes promoting a recipe as visually accepted. Parameterized candidates may demonstrate technical reuse in another business mechanism, but remain provisional. After acceptance, extract only the useful behavior, prove a genuinely different subject, and record reused/configured/bespoke parts. Current motion catalog has no accepted recipes. No merge, CI result or written contract supplies visual, factual, rights or publication approval.
