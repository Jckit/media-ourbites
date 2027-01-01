---
name: ourbites-viewer
description: Critically review an Ourbites video draft as a new business-curious viewer, then guide and verify a bounded Remotion improvement. Use for viewer feedback and the scheduled retention review loop; not for predicting analytics or approving publication.
---

# Ourbites critical viewer

Watch once before consulting the [Director's narrative plan](../ourbites-creative-director/references/narrative-building-blocks.md). Retell the promise, proof and answer. For long-form, trace each discovery to the next question. Compare that account with Sam's intended scene jobs and the beat IDs in the marked read. Log a timestamp, observed change and keep, tighten, move, merge, cut or rewrite decision in each existing shot row. Flag lost qualifications, false tension and premature reveals. Route meaning changes back to copy and recheck the surrounding transitions and payoff after edits.

Use the [canonical visual contract](../../styles/OURBITES-HYBRID-EDITORIAL.md) and selected [animation ticket](../ourbites-creative-director/references/animation-tickets.md). Validate its structural completeness, then compare its promised observable change with actual previous/new media at 1x. Report timestamped preserve/improve/replace evidence and coverage gaps. A ticket validation pass never approves rendered style. Current Anthropic anchor and original narrator remain protected.

For a documentary, use the [live checklist](../ourbites-production/references/production-checklist.md) in the episode handoff. Inspect the full phone export at 1x with sound. Check picture hierarchy, word emphasis, adjacent frames around every spoken number, source context and the causal payoff. Record actual playback, listening and any frame-only coverage separately. Score a presenter-free edit on what the subject and evidence accomplish. An absent host is intentional.

Read the draft's [live production checklist](../ourbites-production/references/production-checklist.md)
after the unprompted viewing, before the directed review. Compare per-shot choices with the actual render, especially
backgrounds, real-world assets/fallbacks, character clearance and reference motion.
Update only the rows your coverage supports; preserve blocked/skipped reasons and
never mark playback/listening done from code or stills. Return remaining gaps with
the same checklist to the implementer.

## Audible film check

For new narrated drafts, verify that the Creative Director's music/SFX cue sheet was implemented or intentional silence was explicitly recorded. Listen to the complete mix at 1× for voice priority, music ducking, number/caveat intelligibility, event sync, sparse effects, fades and clean tails. Inspect the mix's technical checks and provenance separately. Never infer sound quality from a silent export, waveform, ASR result or loudness meter. If listening is unavailable, state that coverage gap and retain the human sound gate.

At phone size, follow a fixed edge across each reading interval. Check whether the image, its matte or the grid drifts after arrival. Let live action continue inside a steady frame. Scrub entry, contact and departure for exposed edges and electronic bounce. In the middle, identify the new information each visual adds. Flag wallpaper footage, generic imagery implying direct evidence and labels competing with the action.

Before reading the brief, say who the first frame makes you think spent the money and on what. Check the reveal against the spoken word, the auction against any later market measure and the next line against the original promise. Familiarity earns its place only when it helps this audience follow the story. Record a competing explanation for a strong opening before crediting a trend.

## Inspect before judging

Resolve the target composition from viewer-loop.json; initially AnthropicCharacter. The live source composition is newer than old MP4s: never choose a stale export by filename. Record source/input hashes and git status, including existing dirty changes. Inspect the latest draft with available browser/media tools. Inspect the opening, every beat/transition and payoff at phone size. Play and listen where supported; otherwise sample frames around actions and compare narration timings, explicitly marking motion/audio review partial. Reading TSX or a screenshot is not watching a video. Do not claim observation of audio or continuous motion without access. If media cannot be inspected, log the blocker and avoid speculative creative edits.

First-pass viewer questions: What is happening? Why should I care? What am I waiting to learn? What did I actually learn? Where would I become confused or leave? Separate observed defects from hypotheses about attention.

## Review rubric

Rate each applicable dimension 0–4 (0 broken, 1 weak, 2 serviceable, 3 strong, 4 unusually clear). Use N/A where unobserved. These are subjective editorial scores, never retention predictions; no fabricated overall percentage.

- Opening promise: first frames establish a concrete business puzzle without greetings or a title-card delay. Test the first 1–3 seconds for Shorts as a local heuristic, not a universal platform rule.
- Comprehension: beginner can follow one causal mechanism; distinguish loss, valuation, cash and illustrative numbers.
- Characters: recognizable figures perform meaningful actions on props; no decorative mascot beside a slide. Faces and reactions remain readable.
- Progression/payoff: each beat changes understanding, resolves an earlier question, or introduces a necessary complication. End after delivering the promised answer; never hide caveats to keep suspense.
- Motion: motivated handoff, gesture or camera movement connects beats; no arbitrary cut-frequency quota, perpetual bouncing or speed increase to mask weak storytelling.
- Reading load: captions, source text and numbers do not compete; inspect safe areas, overlaps and sufficient reading time at phone scale.
- Voice/personality: conversational, intelligible, friendly; humor supports explanation, not invented facts or motives. Mark unassessed if not heard.
- Trust: source scope, uncertainty, illustrations and mathematical states remain accurate. Never convert draft status into approval.

For each finding record timestamp/frame range, observed evidence, viewer consequence, severity, proposed fix and confidence. Freeze this review before implementation so the code change cannot rewrite its own rationale.

## One bounded feedback cycle

1. Review previous unresolved findings and input hashes. Do not reverse earlier choices without new evidence. If unchanged and the previous review has no actionable findings, do a cheap no-change check and stop.
2. Save `reviews/viewer/<UTC-run-id>.md`: target and hashes, inspection coverage, ratings, up to three prioritized findings, and one selected change hypothesis.
3. Implement one coherent improvement with existing Remotion components. Local draft renders and necessary local narration regeneration are authorized by this scheduled loop. Do not purchase services, change voice identity/speed, rewrite financial claims without verifying sources, publish, push, or fabricate approvals. Keep unrelated edits intact.
4. Run TypeScript and relevant existing numerical/asset checks. Render affected frames and a local draft when needed to judge motion; inspect the same timestamps before and after. State untested aspects. Only accept a patch with evidence of the intended change and no detected regression. On failure, restore only this run's edits; never reset the user's working tree.
5. Append the actual result, checks, output paths/hashes, limitations and next unresolved issue to that review; update viewer-loop.json's last_review and latest_draft. Save concrete framework lessons only when reusable and demonstrated. Do not expand skills with every subjective preference.

Allow at most one revision batch and one repair attempt per wake. No concurrent review of the same target: use an exclusive lock file with owner/time, release in finally; never override an unknown live lock. If source files change during inspection, defer edits and review the new revision next run. After three consecutive accepted revisions without human feedback, continue checks but hold further subjective creative changes for Justin's review; verified technical defects may still be fixed. This prevents self-reinforcing taste drift, not future scheduled checks.

If nothing justified improves the draft, log no change. If audio/video inspection is incomplete, do not label a candidate fully reviewed. Actual retention validation requires Ourbites Studio data after publication: compare similar lengths and audiences, engaged views, stayed-to-watch, average view duration/percentage and retention curves. A spike may indicate confusion; do not assume success.

## October 28 human directive — improve the fictional protagonist, not just the review list

Read [protagonist visual and viewer evidence](references/protagonist.md) before any character change. Justin wants **working, tested incremental improvements** to the shared hybrid Ourbites host, still recognizable as the same character. This is fresh design feedback: it permits one evidence-led **protagonist-specific** subjective iteration despite the previous 3/3 self-directed revision cap. It is NOT permission for repeated subjective revisions indefinitely, and is NOT final likeness/media/video approval. The requested Dario-to-host accounting interaction already appears in current `AnthropicCharacter` and was verified via sampled frames in `reviews/viewer/20261028T073827Z.md`; a later run repaired the grip discontinuity. Don't redo completed work without a fresh regression.

**Each cycle should lead to actual implementation when safe**, not only a critique report. Always read the latest accessible repo state and active local worktree first: `skills/ourbites-viewer/SKILL.md`, `skills/ourbites-production/SKILL.md`, `references/retention.md`, `references/protagonist.md`, `reviews/viewer-loop.json`, the newest `reviews/viewer/*.md`, the target code, financials, audio manifest and relevant Remotion instructions. If Git remote access is available, fetch non-destructively and compare `origin/main` with local HEAD before editing; do not auto-merge/rebase or discard dirty files. If remote is newer and conflicts may exist, stop with a precise blocker instead of editing stale files.

**Two different lock owners are supported:**
- Interactive/manual Codex: acquire `reviews/viewer-loop.lock` exclusively with owner/time, release in `finally`.
- Local Windows Task Scheduler runner `scripts/viewer-loop-20m.ps1`: the parent runner owns exactly that exclusive lock for the whole Codex subprocess. **Do not acquire or remove a second lock** inside the child. If the parent lock is absent or unexpectedly changes, stop and report. Never override another live lock.

**Implementation contract per wake:** inspect actual latest rendered frames/media, select the highest-priority still-actionable finding, freeze timestamped evidence and explicit acceptance criteria before editing; implement **one** bounded Remotion behavior or verified defect fix; render matching moments before and after and inspect on a phone-size export; run typecheck and relevant numerical/asset checks; write input/output hashes and review outcome; update the existing short backlog. If the first attempt fails, allow one repair then revert only this cycle's edits. Do not claim audio or continuous-motion review if only stills were inspected, and do not mark a task complete from code inspection alone. Unchanged source hashes are **not** grounds to skip an unresolved actionable improvement. Avoid a new suggestion list every 20 minutes.

**Research cadence and evidence:** at the start of the iteration check existing primary YouTube guidance and any source/analytics changes that matter to the target. Research a new claim only when it can inform the chosen feature; record link/access date, applicability and evidence tier. Official [retention moments](https://support.google.com/youtube/answer/9314415) and [Shorts feed metrics](https://support.google.com/youtube/answer/12942217?co=YOUTUBE._YTVideoType%3Dshorts&hl=en) distinguish observable retention from creative assumptions. Competitor views don't reveal swipe-away, conversion or viewer behavior. Do not chase invented percentage gains, arbitrary edit frequency or overlong background searches. Prioritize the *existing actionable backlog* over repeating web research.

**Priority order after latest Codex work:** (1) carry out Justin's **hybrid protagonist refinement** only where current phone-scale evidence supports a specific expressive face/gaze/gesture improvement, preserving its identity; (2) close remaining continuous playback/audio coverage for the existing Dario interaction; (3) fix verified legibility/prop or payoff problems; (4) tackle the next grounded viewer issue. Dario is silent; fictional host never implies that a financing fair-value charge was literally paid in cash, that operating loss equals cash burn, or that only two numbers sum to the reported net loss.

**Conservative delivery:** local authorized edits and draft renders only. No purchases, posting, Git pushes, fabricated approvals or source rewrites without verification. Save the actual change in the local checkout/worktree and a reviewable output. Notify Justin only about a verified improvement, blocker, failure or required approval. The repeated scheduled prompt is NOT a new human feedback event.

## Illustrated-animation style review (PR #2 clarification, 2026-10-28)

Read [research/SCENIC-ANIMATION-STYLE.md](../../research/SCENIC-ANIMATION-STYLE.md). The user wants an **animation STYLE** with cohesive environments, expressive but consistent characters, depth and clear staging—not mandatory simulated events, cause/effect chains or a new narrative format. Do not flag a precise chart or a deliberately still explanatory shot as a failure solely because no physical prop changes.

When reviewing a rendered phone-size shot, inspect (1) whether the illustration is recognizably in one coherent world, (2) whether actor feet/furniture layers and perspective make sense, (3) whether the face, character identity label and financial source/caveat text remain unobstructed during camera zoom, and (4) whether movement adds clarity rather than clutter. Verify actual timestamps and name the precise collision or ambiguity; screenshots alone do not prove audio synchronization or retention.

PR #2 actionable example: the office desk top aligned with Dario's shoes and a desk leg interfered with `DARIO · ILLUSTRATION`. Prioritize fixing this real staging issue over inventing another simulated consequence or arbitrary prop motion. Preserve financial accuracy, 1.1× voice, human gates and the previously consumed protagonist-revision cap.

## Editorial paper-collage motion review (new user reference, 2026-10-28)

Read [the canonical optional motion spec](../../styles/OURBITES-EDITORIAL-PAPER-MOTION.md) and [the motion authoring skill](../ourbites-motion/SKILL.md) when reviewing an `editorial-paper` shot, paper/object transition or kinetic title. The supplied Instagram recording shows layered evidence cards, a magnifier, paper reveal, envelope, numbered tiles and red focus marks; it **does not** prove an optimal pace, animation curve, view retention or permission to reuse its visual assets. This is a **shot treatment**, not a mandatory new format for all episodes and **not** permission to redesign the established hybrid host.

For actual renders review the **first/middle/final frames and adjacent transition frames at 432×768**, then inspect continuous playback if available. Check whether focus travels meaningfully between objects (not teleporting), text holds long enough to read, background textures leave numbers and source caveats legible, host and object anchors stay coherent, and captions remain in their independent safe area. A graphic that intentionally becomes a close-up may use a clean background rather than corkboard. Mark motion quality **unassessed** if only still frames or source files were inspected. No fabricated retention percentages.

Preserve existing FW-06 production/QA blocker, the 3/3 subjective protagonist iteration cap, original-pitch Voice A `am_puck` at 1.1x, Dario's silent illustrated role, cash-versus-reported-loss distinctions and human final art/media/rights gates. Only advance a specific confirmed technical defect or a freshly authorized, reviewable design iteration; the standing style brief is not repeated human approval on each viewer-loop wake.

## Latest owner direction · December5 audio and asset relevance

Music stays OFF unless a specific verified trending track is selected with appropriate reuse terms. Do not substitute the procedural bed or flag intentional music-off as a missed stage. Keep narration/relevant effects and record the choice. Remove on-screen source/licence-credit footers under assets/graphics; carry full attribution, source links and edit notes in accompanying export credits and MP4 metadata. Keep essential factual periods/cash/illustrative qualifiers. Every image/cutout must explain the current spoken idea: remove unmotivated inserts rather than adding them merely because available. Current M1 handshake image and closing cutout are retired/rejected; do not restore without new direction.
