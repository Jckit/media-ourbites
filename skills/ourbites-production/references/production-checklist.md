## Live production checklist

Keep one working copy in the episode's `PRODUCTION.md`, or in its existing production
handoff if it already has one. Read it on resume; update it when each step is taken,
after changing a shot, before rendering and before handing work to another owner.
Link existing tickets, asset registers and reviews instead of copying their contents.

**Owner:** pending · **Draft/branch:** pending · **Updated:** pending
**Current stage:** planning · **Latest render/revision:** none

Status: `TODO`, `DOING`, `DONE`, `BLOCKED`, `SKIP`.
`DONE` needs a concrete path, ticket, decision or checked frame/timecode appropriate
to that step. Planned, imported or generated does not mean visible in the render.
`BLOCKED` needs an owner and next action; `SKIP` needs a reason. Do not mark an unmet
user requirement skipped without an explicit change of direction. A preview may
continue with disclosed gaps; it must not be presented as complete or approved.

### 1. Before building

| Step | Status | Owner | Evidence / reason / next action |
| --- | --- | --- | --- |
| Latest user direction and approved baseline identified | TODO | — | — |
| Actual reference clip inspected; useful techniques/timecodes chosen | TODO | — | State still/playback coverage; do not claim a missing reference was watched |
| Script, sourced claims and caveats checked; editorial approval/provisional state recorded | TODO | — | Link existing manifest and approval |
| Transcript and matched passages compared | TODO | — | Record a short timecoded Our Bites or Our Future transcription. Pair the reported and conversational versions of one mechanism when available. Distinguish heard from read and document the new writing decision. |
| Ourbites Copywriting applied | TODO | — | Record one answer, the tempting wrong explanation, proof and its limits. Try three opening pairs. Record the winner, why it leads into line three and what the cover promises. |
| Director and Sam agree on the story | TODO | — | Record format, archetype, central promise, scope and evidence. A Short answers one question. For long-form, trace each related question through evidence, discovery and implication to the next question. |
| Director reviews every narrative beat | TODO | — | Run prepare_copy.py with --require-narrative. Inspect each scene job, viewer change, cue, source, visual anchor, staging, pace, movement, caption choice and both joins. Cut repetition and return unsupported or changed meaning to copy. |
| Familiarity and opening choice | TODO | — | Compare the first two lines and first image for a concrete surprise, a familiar reference and a direct lead. Verify identity, transaction, source and rights. Date any trend evidence by audience and metric. Record the decision, evergreen fallback and first frame of the reveal. Recheck the silent cut for accidental spoilers and false associations. |
| Opening and payoff tested aloud | TODO | — | Listen to the opening and ending together. Check the middle without visuals for who paid whom, what changed and what stayed fixed. Compare with the previous read if present. Record text-only work separately from listening and human selection. |
| Emphasis marked in the episode source | TODO | — | One intended stress per spoken sentence, pause after it, delivery note and picture response. Compile the clean text and marked read using scripts/prepare_copy.py. |
| Opening image and visual answer paired | TODO | — | What question is visible without a title? Identify the object that changes, the consequence and any claim a viewer might infer incorrectly. |
| Shot plan/tickets identify what changes on screen and what the viewer learns | TODO | — | — |
| Creative Director plans caption emphasis against picture | TODO | — | For each beat identify the intended focus, the visible action and the candidate phrase or reason to keep the caption quiet. Spoken stress and transcript tags are suggestions. |
| Documentary mix planned | TODO | — | Aim for 40% footage, 25% real photos, 20% explanatory graphics, 10% documents, 5% conceptual imagery and 0% recurring presenter. No generated minimum. Identify the subject, source, permissions, in/out points and fallback. |
| Real activity in the middle | TODO | — | Name the action before, during and after the main figure. Log genuine source and timecodes, check for black frames and repetition, give the action room and verify that the film shows the intended process. Keep illustrative archive distinct from event evidence. Compare an open crop with a period frame only if the latter adds context. Check the edges through the transition. |
| Photographic assets and credibility | TODO | — | Check materials, perspective, light, edges and scale in the actual composite. Replace icon-like or toy-like props. Record generatedLayers, purpose, frame ranges, prompts, hashes and fallback. Identify hypothetical examples in frame where needed. Confirm none imply a real acquisition, historical event or financial fact. |
| C editorial documentary applied | TODO | — | Inspect the entire phone frame. Is the genuine subject dominant? Remove ornamental surroundings and redundant props. For generated cutaways check photographic lighting, scale, optical detail, object geometry and factual ambiguity. Return to verified evidence for the claim. |
| Senior editor’s rough cut planned | TODO | — | Name the authentic evidence that anchors this story, the moment to hold and the change that needs graphics. Say what would be lost without the observer or effect. |
| Story-specific opening and payoff | TODO | — | Inspect frame zero muted. Name the visual idea, where it leads and the evidence it hands off to. Count every generated insert including cover art, record exceptions and check the answer stays hidden until spoken. |
| Reference speech matched to picture | TODO | — | Record rank or views, source, timestamp, what is said, what appears, and which technique transfers. Distinguish caption reads from listening. Write the new first pair from evidence, using ordinary speech. |
| Asset and grid pass | TODO | — | Specify the action, the fixed anchor and the reading frames. Keep the grid still unless the whole composition moves intentionally. Check the travel midpoint and the first, middle and last held frames for drift, gaps and detached labels. |
| Evidence in the middle | TODO | — | For a long explanation identify what authentic detail changes understanding, what remains in view and why the next layer enters. Check scale, origin and rights. Distinguish context from proof. If a single source is clearest, record why it holds. |
| Recut audio | TODO | — | Preserve the selected original. Check take hashes, full words at joins, audible emphasis, measured number cues, refreshed captions and effects. Compare at matched ideas if durations differ. |
| Voice continuity and spoken copy | TODO | — | Remove spoken stage directions where the image carries them. Mark protected continuous passages in the take plan. Listen across every join in the mix at 1× for changes in identity, room tone and pace. Log source times and any remaining pickup. |
| Object and video layers | TODO | — | Name the anchor, independent insert, entry word and exit. Check crops and overlaps on entry, mid-move and landing at phone size. Keep footage running through resizes. Explain full-screen replacements and record generated overlay time separately. |
| Story and visual payoff | TODO | - | Name the agreed subject and central question. If one example starts to take over, keep it as a chapter or get a separate decision on a new topic. Read the hook and last sentence together. Which decision created the risk, who felt it, and which intervening action explains the outcome? Cut a parallel anecdote if the ending only works as a metaphor. |
| Character and layer timing | TODO | - | Where a reaction matters, identify the person, the word that earns their entrance, the landmark that stays visible and the foreground occlusion. Separate a held photo cut from a moving cutout. For a pair, check both travel paths and the silhouette at rest. Keep eyes and mouths clear, hide residual crop edges, and remove background layers that compete with the action. For an entrance, verify travel, crossing, landing and exit against the same shot with that layer hidden. Keep only changes that add information or emotion. |
| Before sourcing a key beat | TODO | — | In the shot row, connect the actual words to what the viewer must recognize. Select the most specific evidence. Distinguish an identifying example from an eyewitness image. Record which asset must still be visible on the next word. |
| Source and screen suitability | TODO | — | Director records two decisions per key image. What can this source establish? Does its silhouette, era, light, detail and angle work at delivery size? Compare at least one alternative for a weak hero. Keep evidence as context when a close-up fails. |
| Archive framing | TODO | — | Mark clean scan bounds and focal subject, choose an inset, immersive view or separate foreground. Check the strongest zoom, all four edges, headroom, both sides of the cut and motion behind the frame. Avoid mattes inside mattes. |
| Director selects and styles each asset before motion | TODO | — | Link the original ID, hash, rights and selection reason. Record native crop versus largest master pose, framing, mask, grade, shadow and overlap. Inspect edges on light and dark. Use screenshots for direction or screen evidence only. Reopen for substitutions. |
| Before extending a new treatment | TODO | — | Render a representative sentence with sound. Compare to the old edit on the same clock, including entrances, crossings, brief overlaps and exits. Describe the improvement without reading subtitles. Record any defect, correction and recheck in the existing handoff. |
| Picture versus subtitles | TODO | — | For each beat, identify a physical action or emotional detail and remove redundant display text. With captions on, check the picture adds something. Hide captions and verify the action still reads. Preserve units, source evidence and necessary caveats. Record one before/after frame and any text still needed. |
| Picture continuity checked in motion | TODO | — | For each change of setting record the shared detail or reason to cut, overlap frames and landing point in the shot row. Check before, middle and after in the export. Watch at 1× with sound for flashes, frozen action, competing titles, early numbers and cut fatigue. Repeat with the same audio after changes. |
| Background, authentic-media and character choices made for every shot below | TODO | — | — |
| Environment direction recorded for every shot | TODO | — | Use version 2 tickets. Name the setting, light, depth planes, action or intentional hold and what carries into the next shot. Mark real locations separately from illustrative sets. Validate with --require-environments. |

### 2. While building each shot

Add one row per shot. Include narrative beat IDs in the first cell. Reuse an ID across
shots when one idea needs several images. In the last cell record the actual time,
what viewers learned and the keep or revision decision. Recheck both joins after edits. In each cell record `status: choice → implementation path`.
The final column records actual rendered inclusion/clearance separately. Update
affected cells when code, assets or direction changes; recheck invalidated evidence.

| Shot / owner | Background | Environment and continuity | Real-world media | Reference / motion | Subject and primary medium | Director caption choice | Rendered check |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Pending | TODO: grid and grade | TODO: ticket ID, place, three planes, light, action or hold, handoff | TODO: genuine media or justified fallback | TODO: technique and component | TODO: lead, medium, start frame, recurring host absent | TODO: link beat in caption-direction.json, phrase treatment or plain and why | TODO: revision and frame, actual setting, focus and clearance |

- **C per shot** — Record the source or conceptual insert, the focal point that survives the edit, which plane moves, the intended hold and what the viewer learns. Keep archival text clear and hide later amounts until spoken. A still or clean cut is valid.
- **Viewpoint and purpose** — Track the starting scale, the visual handoff and where the eye lands. Let Justin narrate. The subject owns the frame. Reserve OurbitesPresenter for a separately directed alternate cut.
- **Background:** apply the chosen background in the composition; check it in the
  render. A generic fill is not a substitute for a requested supplied grid.
- **Real-world media:** evaluate where authentic assets add context or evidence;
  do not force them into every shot. Link source, rights status, actual local asset
  and required attribution in the existing register/export credits. Unavailable/uncleared media
  stays `BLOCKED`; name the rendered fallback and the gap. A found URL is not use
  permission, and a researched asset is not an implemented asset.
  A fallback keeps a draft runnable; it does not fulfil an explicit request for
  real-life assets. Investigate a source/terms-verified alternative before spending
  another pass on cosmetic changes while that requested production gap remains open.
- **Historical objects:** find the actual document, certificate or period advertisement. Check issuer, date, class and provenance, and identify any illustrative example. Animate the printed object itself.
- **Real-world media treatment:** use a soft rounded-corner frame, light edge and
  restrained shadow by default (`EditorialMediaFrame`), keeping any crop/reveal
  inside its rounded mask. Keep essential context qualifiers in the film;
  put source/licence attributions in accompanying credits and metadata, not on-screen footers.
  A different treatment needs explicit shot direction; raw rectangular imports
  do not satisfy the current Ourbites photo-treatment brief. Background-removed
  subjects may instead use clean natural alpha edges and a restrained shadow;
  record the edit/derivative provenance and keep archival/context qualifiers.
  Each image must support the spoken mechanism; availability alone is not a reason to include it.
- **Persistent background:** keep the supplied checkered rear plane visible through
  the whole film and lower caption/presenter area. Use a continuous motion clock,
  sufficiently visible texture and gradual colour blends, not whole-scene colour cuts.
- **Motion/reference:** identify the implemented object action, transition or
  timing choice. Copying a palette/character alone does not apply animation style.
- **Casting** — Check for an unintended host layer. Verify the identity, permissions and context of real people in the edit.
- **Graphic check:** inspect numbers, labels, caveats, source placement and object
  continuity through transitions, not only the settled endpoint.

### 3. While assembling

| Step | Status | Owner | Evidence / reason / next action |
| --- | --- | --- | --- |
| Rough cut preserves the intended story | TODO | — | Compare the silent picture and audio-only read against the beat map. Note missing evidence, confusing bridges, early reveals or manufactured suspense by beat ID. |
| Selected narration/version, permission and playback settings used | TODO | — | Link selected audio contract; do not inherit an older fixture's voice settings |
| Emphasis heard in the actual take | TODO | — | Listen without picture. Which words stood out? Record weak reads, long tails, corrections and retained takes. Check that the cut and caption follow the stressed idea. Mark alignment pending until the selected mix is measured. |
| Spoken figures bound to measured word cues | TODO | — | Use `spokenCueStart` with the selected voice track. Map each amount, year or count to its spoken token (and line ID if repeated). Identify intentional contextual figures separately. |
| Scenes retimed to actual narration | TODO | — | State provisional timing if audio is not final. For sequential cuts compare ticket edges and order with `python scripts/validate_animation_tickets.py TICKETS --render-props LOCAL_PROPS`. |
| Word captions and semantic highlights applied | TODO | — | State measured versus provisional cues and bind to the actual WAV |
| Director approved phrase styling | TODO | — | Compare the measured read with the moving picture. Confirm beats cover every group in caption-direction.json. Set the exact accents, color, size and motion or choose plain. Run `python scripts/build_captions.py <clock.json> --require-direction` before production. Check units for full names, brands, amount and denomination, and meaning-bearing phrases. Keep emphasis consistent across each unit while revealing each word on its own cue. Verify the Ourbites template font, transcript case and fine dark outline on every accent. Check phrase motion, contrast and quiet beats at phone size. Keep qualifiers with figures. Verify no caption anticipates a reveal or covers moving artwork. Record example times and exceptions. |
| Voice continuity across pickups | TODO | — | Listen across each splice at 1x with the previous and following sentence. Compare tone, pitch, noise floor and level. If a join changes speaker identity, audition a continuous sentence from the approved voice before EQ or pitch fixes. Recheck measured words and graphics against the final mix. |
| Caption template applied to measured words | TODO | — | Use styles/captions.json and CaptionGraphic. Record the font, longest line in characters and pixels, and SRT path. Check word coverage, figure onsets, pauses and the widest line on the encoded phone copy. Rebuild after timing, type or width changes. |
| Music decision made; chosen track/rights/ducking implemented, or intentionally none (current default: OFF unless a verified trending track is selected) | TODO | — | — |
| SFX decision made; purposeful cues/rights/mix implemented, or intentionally none | TODO | — | — |
| Full-sequence transitions, focal hierarchy and payoff assembled | TODO | — | — |
| Senior editorial finish reviewed | TODO | — | At phone size record the strongest cut and the first moment that feels staged, childish or interchangeable. Check who or what leads, duplicated text, tone and sound bridges. Give times and a keep or change decision. |

### 4. Before handing over this draft

| Step | Status | Owner | Evidence / reason / next action |
| --- | --- | --- | --- |
| Viewer retells the story at 1× with sound | TODO | — | Before showing notes, ask for the answer and supporting evidence. For long-form, check each chapter's discovery and why the next question follows. Director compares with Sam's promise, records timestamped gaps and verifies fixes through the ending. |
| Creative Director checks caption hierarchy in the export | TODO | — | Compare accented and quiet beats at phone size, then play the full cut at 1× with sound. Check that the intended word or visual leads. Record times, collisions, fixes and rechecks in the shot rows. Reopen affected rows after any picture, audio or caption change. A passing build cannot sign this off. |
| Lead medium measured against the encoded cut | TODO | — | Use scripts/visual_mix.py with the actual frame count. Inspect cut boundaries and fallbacks. Count each frame once, including the final hold. Explain deviations and verify no recurring host overlay. |
| Environment continuity checked on the encoded film | TODO | — | Compare matched shots at phone size. Identify the visible place, how the action connects across cuts and what remains legible. Check foreground crossings, edges during camera travel, held shots, lighting, chart and caption clearance. Record the lead separately from any generated layers. |
| Changes of setting reviewed in motion | TODO | — | Name the visual anchor and record the outgoing and incoming frames. Check the lead-in, both frames at the cut and the landing, then review at 1×. Flag abrupt light changes, repeated dips, blank holds and competing titles. Keep number and caption cues on the narration. Record frame-only coverage separately. |
| Generated imagery checked against real sources | TODO | — | Log asset ID, purpose and visible interval for each generated layer, including secondary layers. Compare declared duration with the actual edit. State zero when absent. Check the return to authentic material on the claim and replace any art that could pass for evidence. |
| Director checks finished asset appearance | TODO | — | Link the export and timecodes. Compare the largest rendered pose with its source. Check focus, edges, relative scale, lighting, occlusion and caption clearance at entry, hold and exit on a phone. Record fixes and recheck or mark BLOCKED. Keep independent Viewer and owner review separate. |
| Per-shot rendered checks completed at phone size, including backgrounds and authentic assets | TODO | — | Link current render; cover opening, explanation, transitions and payoff |
| Meaningful context/framing/pose changes match the brief; holds have a reading purpose | TODO | — | Check actual progression, not a movement quota or an invented retention score |
| Story checked muted, then with narration | TODO | — | Record the first-frame question, changed state and unaided answer. Identify confusing imagery and separate full playback from frame sampling. |
| B2 reference and new cut compared at matched story beats | TODO | — | Give timecodes, readability, any over-animation, evidence of visual continuity, actual shared components and bespoke work. Record playback coverage separately. |
| Rebuild evidence and editorial reuse recorded separately | TODO | — | Link local input hashes, clock, tool and font versions where known, command and output comparison or untested gaps. For another story, name one shared technique and one bespoke decision at matched beats. |
| Motion between cues checked at phone size | TODO | — | Check the first second, the approach to each key noun or figure, the reaction afterwards and each caption-free pause. Record the incoming object, what it explains, where it lands and how it clears, or a specific reason for a still. Check the actual frame before the reveal for empty staging or early numbers. |
| Transition clearance verified on encoded frames | TODO | — | Check extreme poses, caption travel, title changes, overlays, moving scale labels and evidence qualifiers. For a style comparison keep audio, script and timing fixed and link both full films. |
| Numerical reveals verified in the final encode | TODO | — | For each claim check the frame before the word, the reveal and the readable hold. Include units, legends and bars that could disclose it early. For a comparison identify the denominator, period and basis. Check the drawn count against the spoken multiple. Check at 1× with sound and record cue/first-visible times and listening coverage. Recheck after voice or tempo changes. |
| Motion between shots | TODO | — | Name the object or action that connects each major cut. Record approach, contact, reading hold and exit frames. Inspect the actual midpoint and adjacent frames for double images, detached labels, exposed gaps and caption collisions. Compare with the prior edit at 1× when revising motion. |
| Editorial continuity and payoff | TODO | — | Check one visual connection across cuts, separate asset entrances, unobstructed faces, no false association between prices, an earned return to the opening and an audible last syllable. |
| Editable FilmCraft handoff | TODO | — | Follow styles/FILMCRAFT-EDIT.md. Reopen the linked project, count original and treated assets, test independent picture, text, motion captions and voice/SFX. Record version and full export. State which effects need regeneration. |
| Actual 1× playback and listening checked | TODO | — | Record separate coverage; sampled stills cannot complete this row |
| Word boundaries heard against the mix | TODO | — | Listen across each amount, year and closing comparison, including the preceding word and final syllable. Check whether a caption clears mid-word or a figure appears during the prior phrase. After trimming audio, align the picture, overlays, effects and editable subtitles to the revised recording and replay. |
| Caption sync/clearance, graphic labels and source caveats checked | TODO | — | — |
| Relevant technical checks run on current revision | TODO | — | — |
| Viewer response | TODO | — | Name the likely early exit, mid-story question and promised payoff. Record why the next image earns attention and the timecode. After approved publication compare actual watch duration, percentage viewed, early exits and shares per engaged view with similar releases. Keep unobserved metrics pending. |
| Human review status and remaining gaps stated explicitly | TODO | — | Code/CI/checklist completion is not approval or publication permission |

**Next owner/action:** pending
**Open gaps:** list the remaining TODO/DOING/BLOCKED items, including knowingly
missing assets or incomplete media coverage. Do not silently drop them on handoff.
