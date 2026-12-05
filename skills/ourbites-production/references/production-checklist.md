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
| Shot plan/tickets identify what changes on screen and what the viewer learns | TODO | — | — |
| Background, authentic-media and character choices made for every shot below | TODO | — | — |

### 2. While building each shot

Add one row per shot. In each cell record `status: choice → implementation path`.
The final column records actual rendered inclusion/clearance separately. Update
affected cells when code, assets or direction changes; recheck invalidated evidence.

| Shot / owner | Background | Real-world media | Reference / motion | Character role | Rendered check |
| --- | --- | --- | --- | --- | --- |
| Pending | TODO: selected grid/color/environment | TODO: genuine photo/logo/footage/source document, or justified original fallback | TODO: chosen technique → ticket/component | TODO: purpose, corner/scale or justified absence | TODO: render revision + timecode/frame; what is actually visible |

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
- **Character:** keep the selected identity; check whether the appearance adds
  meaning and whether the face/body covers evidence, captions or sources.
- **Graphic check:** inspect numbers, labels, caveats, source placement and object
  continuity through transitions, not only the settled endpoint.

### 3. While assembling

| Step | Status | Owner | Evidence / reason / next action |
| --- | --- | --- | --- |
| Selected narration/version, permission and playback settings used | TODO | — | Link selected audio contract; do not inherit an older fixture's voice settings |
| Scenes retimed to actual narration | TODO | — | State provisional timing if audio is not final |
| Word captions and semantic highlights applied | TODO | — | State measured versus provisional cues and bind to the actual WAV |
| Music decision made; chosen track/rights/ducking implemented, or intentionally none (current default: OFF unless a verified trending track is selected) | TODO | — | — |
| SFX decision made; purposeful cues/rights/mix implemented, or intentionally none | TODO | — | — |
| Full-sequence transitions, focal hierarchy and payoff assembled | TODO | — | — |

### 4. Before handing over this draft

| Step | Status | Owner | Evidence / reason / next action |
| --- | --- | --- | --- |
| Per-shot rendered checks completed at phone size, including backgrounds and authentic assets | TODO | — | Link current render; cover opening, explanation, transitions and payoff |
| Meaningful context/framing/pose changes match the brief; holds have a reading purpose | TODO | — | Check actual progression, not a movement quota or an invented retention score |
| Actual 1× playback and listening checked | TODO | — | Record separate coverage; sampled stills cannot complete this row |
| Caption sync/clearance, graphic labels and source caveats checked | TODO | — | — |
| Relevant technical checks run on current revision | TODO | — | — |
| Human review status and remaining gaps stated explicitly | TODO | — | Code/CI/checklist completion is not approval or publication permission |

**Next owner/action:** pending
**Open gaps:** list the remaining TODO/DOING/BLOCKED items, including knowingly
missing assets or incomplete media coverage. Do not silently drop them on handoff.
