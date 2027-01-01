# Animation tickets v1 and v2

Keep version 1 for earlier projects. Use version 2 for documentary work. On every ticket include an environment with place, lighting, action and handoff, plus three distinct layers. Run `python scripts/validate_animation_tickets.py TICKETS --require-environments`. For a sequential cut supply `--render-props PROPS` with source seconds in the cues array, including the final boundary.

Director decides **what changes and why**; motion design supplies **how it moves**;
Codex/Remotion implements; Viewer compares actual output. This is an authoring
contract and offline validator, not an automatic director, renderer or downloader.

```sh
python scripts/validate_animation_tickets.py episodes/002/animation-tickets.json
python scripts/validate_animation_tickets.py examples/warehouse-animation-tickets.json
```

Paths are repository-relative; timing uses source-audio seconds (convert to rendered
time using the episode playback speed). Geometry uses declared composition pixels.
For a sequential film, pass `--render-props PATH` to compare every ticket edge
and transition order to the local source-time `cues` array. Use the actual cut's
props. This check is separate from looking at the frame where a number appears.
Keep private audio and render props out of source control.

The [machine-readable schema](animation-tickets.schema.json) is the shape authority.
The standard-library validator implements only its used keywords; unsupported schema
keywords fail rather than silently passing. It additionally checks claims, transitions,
reading regions, timing and declared usable asset references. It does not verify
factual meaning, rights evidence, or subjective art quality.

| Field group | Director/motion decision |
|---|---|
| scenario_kind / episode_manifest | Existing episode claim IDs, or explicitly fictional synthetic claim IDs; no synthetic claims added to a real ledger |
| visual_thesis / takeaway / hero | Recognizable object, start → action → end and new viewer understanding |
| layers / camera / actor | Depth ordering, framing/pivot, host choice, gaze, shared contact anchor and occlusion ownership |
| motion | One point for intentional hold or four cubic spatial controls; independent four-value temporal Bézier; anticipation, settle and overlap intent |
| timing / reading | Named narration cue, source interval, provisional/measured/none word timing, bounded caption/source rectangles and reading hold |
| transition | continuity names the same hero in the next ticket; motivated-cut/clean-cut name next ticket and reason; end has no target |
| assets | Director request ID/purpose/source class, declared rights state, exact local path only if usable, evidence and original fallback |

No external need is valid: empty assets plus an explicit reason. A pending asset
must not be supplied as usable bytes. Declared approval is not an approval receipt;
issue43 must enforce hash-bound rights/provenance before production rendering.
Caption/source rectangles protect reading space in the plan, not automatically in
Remotion. Implementation must apply them and inspect actual collisions.

## Asset handoff

Use the existing asset request ID to connect the ticket, media register and treatment. Keep treatment details in the existing shot direction or a manifest consumed by the renderer. A change to the original, crop, grade or largest pose reopens the director's visual check. Preserve the existing rights gate.

For original-photo cutouts, follow the episode cutout manifest. Record the source, dimensions, crop in native pixels (left, top, width, height), silhouette in the same coordinates, brightness/contrast/saturation multipliers, rim in master pixels and maximum display width. Inspect actual detail within the crop. A large file with a tiny subject is a poor candidate.

```sh
python scripts/verify_cutouts.py out/episodes/ID/portraits.json --proof out/portrait-check.png
```

Choose a new PNG name for each local review. Inspect each row at 100% over light and dark before motion. Use the same command without `--proof` for a file and crop check only.

[DirectedCutout](../../../src/framework/motion/DirectedCutout.tsx) derives height from the crop and checks scale during motion. Keep each subject on its own track with its own onset. Check both edges during overlap.

## Contrasting examples and implementation boundary

- Anthropic `episodes/002/animation-tickets.json`: current PR41 note extraction →
  held note/stamp continuity. Uses existing remeasure/cash-distinction claims;
  binds the existing Dario hand to the transformed note corner. Prior PR41 render
  is evidence from that PR, not a new render from these tickets. The authentic
  wordmark request remains pending with an explicit text fallback.
- Synthetic `examples/warehouse-animation-tickets.json`: parcel/scanner → clean
  cut to stock-release dial. Different objects, time scale and actor framing;
  explicitly fictional, no sourced-company claim. **Not rendered or accepted.**

The same schema/validator handles both with no Anthropic branch. Neither example
is a recipe approval or an executable scene configuration. Remotion implementation
still maps ticket intent to existing components; automatic mapping is not claimed.

## Viewer evidence packet

Before editing, record one hypothesis and a short preserve/improve/replace matrix.
For prior/new/reference clips record paths/hashes, 1x playback and listening coverage,
then timestamped observations of: hook; object/contact change; transitions/framing;
mobile hierarchy; acting/brand assets. Say what regressed. Fail repeated panel growth,
static boards disguised by camera drift, missed hand contact and identical-ease
choreography. A validator pass cannot detect these failures.

For a major replacement, follow the canonical style's two-concept, selected 5–8s
proof gate; an ordinary bounded fix inherits the current idea. This contract batch
changes no shot and therefore does not invent a new animation to demonstrate activity.
Reference-quality calibration remains **open**, as do human playback acceptance and
issue44's distinct-topic visual reuse proof. Keep issue45 open until its remaining
media/proof requirements are met; do not close it on documentation/CI alone.
