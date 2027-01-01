# Editable Ourbites delivery

The review export comes from the editable sequence. Keep the delivery private until source, voice and creative approvals are recorded.

## Direct the edit

- Give the viewer one connection to follow between scenes. Repeat a position, object, price shape or sound across a cut. With two separate deals, clear the earlier label before the next subject takes over. Check for an unintended causal claim with sound off.
- Choose one readable anchor. Move the environment, masked subject, evidence and figures independently. Preserve depth and contact shadows. Inspect both entrances, the overlap and the exit. Never obscure a face with a product. Inspect real sources and treatments at final scale. Label period stand-ins accurately in the source log.
- Reveal figures and units from the measured word clock. Build the comparison only when both inputs are known. Check preceding, onset and held frames. Keep estimates dated. Return to an opening detail on the payoff and let the last syllable finish.
- Use individual, quiet object sounds tied to an action. Keep the voice independent. Keep music out unless explicitly directed. Check transitions in the rendered audio.

## Build from resolved local inputs

The generic API in [filmcraft_timeline.py](../scripts/filmcraft_timeline.py) targets FilmCraft CLI schema 15 on a 1080 × 1920, 30 fps sequence. Set FILMCRAFT_CLI if needed. The CLI probes real media, creates bins and supplies native defaults. Use a fresh ignored build directory. Never rebuild inside a manually edited delivery.

1. Prepare local Edit/Sources (originals), Edit/Artwork (separate transparent masks and graphics), Edit/Sound (voice WAV and individual cues) and Edit/Type. Use unique filenames across bins. Archive pictures, cutouts, native text and sound remain independent. Never substitute a poster frame or finished video for a timeline.
2. Build the production clock and caption pages with the existing caption workflow. With Chrome, Playwright, esbuild, the pinned channel font and FFMPEG available, run `node scripts/filmcraft_captions.cjs <build-directory>` against clock.json and captions.json. This writes phrases.json and a transparent 1080 × 360 motion strip. Each phrase is independently trimmable. The alternate native text track permits direct wording changes with a font fallback. For exact word animation after a rewrite, regenerate the clock, direction and strip together.
3. In an episode adapter use Timeline(root, name, video_names, audio_names, frames). Call art, visual, text, sound, marker and captions. Lanes start at 1. Poses are absolute (frame, center x, center y, width px, optional opacity percent, optional rotation degrees). Text uses baseline y and width 1080 at nominal size. End frames are exclusive. Use bar for a fixed-height horizontal reveal. Save to a new .fcproj file. Existing files are protected. Project media uses absolute paths. Use relocate for a new local copy.
4. Reopen using the installed CLI. Render representative frames including a live text substitution. Export the entire sequence without offline overrides, verify every link and compare with the packaged project. Watch at phone size at 1× with sound, inspect adjacent frames and record coverage, source caveats and unresolved approvals in PRODUCTION.md.

## Give a visual time to land

Choose the anchor and the moment it needs to be read. In a comparison, keep the unit, origin and first amount in place while the next view or amount arrives. Use proportional lengths for quantities on the same scale. In an investigation, hold the relevant passage while the highlight advances. Live action often supplies all the movement a shot needs.

Use `settled_poses` from `scripts/filmcraft_motion.py` with `Timeline.visual`. The rest pose is (x, y, width[, opacity, angle]). Omit both moves for a fixed shot. Each optional move takes (frames, offset x, offset y). A layer that starts at frame 10 and stops before 90 with a 10-frame entry and an 8-frame exit holds from 20 through 81. Use the same offsets and times for registered parts.

```python
poses = settled_poses(10, 90, (540, 640, 960), enter=(10, 1080, 0), leave=(8, -1080, 0))
timeline.visual(3, 'detail.mp4', poses, 90, source=60)
check_reading_hold(timeline.tracks['V3']['items'][-1], 20, 82)
```

The check covers source-relative native transform, crop and opacity keys. It cannot catch motion inside footage or a shift in another layer. Check those in the export at 1×. When the shot needs a different framing, cut on the action or use a short purposeful reframe between holds. Avoid filling a pause with automatic scale or rotation changes.

## Direct the motion between shots

For each important cut, write a short instruction in the existing shot ticket. Name the outgoing subject, the physical edge or action that leads the eye, the incoming detail and the first frame that must be legible. If the action is complete, a clean cut may work better than adding motion.

- Use the physical properties of the object. A coin can roll and turn face-on. Paper can slide under a price that stamps into place. Evidence needs a still reading interval. Keep a price and its backing together.
- Separate a long approach from a short settling movement. Use an arc for a loose object, an accelerating departure for a fast exit and a controlled change in framing for a close-up. Allow different depths to start and stop on different frames. Avoid a uniform easing preset for the whole reel.
- When switching scale on one object, cut on its motion. Align the point of interest, then hide the original on the first frame of the close-up. Check the return too. Two visible copies through a dissolve create a double image.
- Keep masks attached to the passing edge. Inspect the midpoint for uncovered gaps, clipped faces, flashing remnants and price labels stranded on the next scene. Check captions and sound separately at phone size.

[filmcraft_motion.py](../scripts/filmcraft_motion.py) provides editable paths and native effect keys in sequence frames, converted to source-relative time. Supply a protected track list for directed type and the channel bug. Audio is always protected. Use `pose` for center, width and angle and `key` for independent motion or effect parameters. A pose is opaque by default, so set any necessary opacity curve after the pose. Use the actual installed CLI for effect defaults.

## Choose a source and a screen role

Record both decisions in the existing shot row before committing to a hero image. A historically useful photo can make a poor foreground cutout.

| Decision | Inspect | Action on failure |
| --- | --- | --- |
| Source suitability | Identity, period, event, context, rights, provenance and what this particular image actually proves | Reject incorrect eras, retain a caveat for illustrative examples, keep clearance open if uncertain |
| Screen suitability | Recognizable silhouette on the spoken word, focal detail, view angle, light, clean edges, legible action and native resolution at the largest pose | Compare a second candidate in the same cut. Demote a weak hero to context or use a relevant detail from a better source |
| Time on screen | Name the word that earns the entrance, then name the next word that changes the subject | Retire the object when attention moves elsewhere. Bring it back only when something about it has changed |
| Frame integration | Remove scan markings and redundant borders. Keep headroom, eyes, important hardware and picture edges clear of subtitles and branding | Move the crop inside a fixed aperture. Make a purposeful full-bleed shot only if it can carry the composition |

For a scan, inspect the entire original. Record the safe left, top, right and bottom bounds as fractions of the uncropped image. Use [filmcraft_picture.py](../scripts/filmcraft_picture.py) to place the camera on the actual subject. Its framing function keeps corners stationary while the image moves. Give layered photographs the same boundary with contain_foreground, or clearly break the edge with a complete silhouette. Never expose a rectangular cutout base below a rounded frame.

Check the source pixel crop against the largest pose at both 1080 and 432 wide. For example, a 1.6× enlargement at master size uses 0.64× at phone size. Inspect fine hair, film grain, document text and metallic edges at actual size before keeping such a crop. Record the difference. Use the original for new edits. An interpolated or sharpened version cannot supply missing historical detail.

## Test attention on the finished film

Before playback, predict the one point a viewer may leave and why. At 1× note when the promise becomes clear, when the middle changes the question and when the payoff arrives. Listen separately at joins and financial figures. Check selected frames with captions hidden. Would the viewer understand what changed? A new piece of evidence, a decision or a visible consequence can justify a cut. More motion alone cannot.

After an authorized release, use the platform's actual average view duration (AVD), average percentage viewed, early abandonment and engagement (e.g. shares per engaged view). Log the platform, date range and denominator. Compare similar topic, duration and audience cohorts at the same age. Match dips or rewatches to shot times. Check for confusion before attributing a spike to interest. Carry one falsifiable change into a subsequent comparison. Keep missing observations pending and separate these measures from creative ratings.

## Documentary edits on a local picture cut

Use only the techniques the shot needs. `filmcraft_documentary.resume` takes existing native templates. Use plain still, live text and audio templates. `recut` maps old to new beat boundaries for graphic keys. Move source footage at native speed and remeasure changed words. `comparison_units` checks price-equivalent grids. A grid counts units of a stated baseline, never a rate of return. The optional receiver from `scripts/filmcraft_period.cjs` fits an 810×610 inner picture at (90,230) for a 1040-wide frame centered on (540,555). Use the original video underneath and check the whole transition at phone size.

For the optional frame, print border and comparison grid run `node path/to/scripts/filmcraft_period.cjs "Print label" 5 2` from an ignored working directory with an empty Native/Artwork subfolder. This example produces ten cells. The column and row counts must match the comparison. Check the arithmetic with `comparison_units` before using any grid. Use the actual period and source context for the label. Only import the layers the shot needs.
