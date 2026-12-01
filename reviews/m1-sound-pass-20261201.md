# M1 music and effects review pass · December 1

Alex · base `1acacdb` · same temporary-repository M1 PR #25.

Justin identified the missing music/SFX stage. Creative Director step 8 already owned sound direction and the cue sheet; its implementation and audible review had been omitted. The project skills now make that handoff explicit: Creative Director directs music/effects and provenance, Production implements the timed mix, Viewer checks the actual audible film. Intentional silence must be recorded rather than assumed.

## Delivered candidate

- Complete local narrated review MP4 with a restrained original music bed and six selected material/action effects. The private narrator audio, mixed soundtrack and hash-bound receipt remain under ignored `out/`; no voice data is committed.
- Original non-voice music/SFX assets under `public/ourbites-audio/`, with authoring method and SHA-256 provenance. They use sine-based synthesis and seeded noise; no external samples or reference soundtrack are used. The cue is a listening candidate, not an accepted sonic identity.
- [Episode sound direction](../episodes/002/audio-cues.md) and [machine-readable cue sheet](../episodes/002/m1-sound-cues.json). Effects mark the paper lift, charge lettering, print stroke, ledger landing, server start and binder reveal. No effect is added to every cut or motion.
- Local reproducible sound helper with asset verification, cue bounds/tails, narration-duration protection, music looping/fades, lookahead speech ducking and peak headroom. It does not resynthesize, pitch-shift or retime narration. The press cues follow its existing normalized local motion clock.

## Verification and coverage

Five targeted audio-environment tests pass: silence/duck behavior, lookahead/recovery, actual press-clock cue resolution, rejection of malformed cues or changed/unregistered assets, and all registered original asset hashes/formats/peaks. Full candidate mixing completed successfully. FFmpeg decodes the final MP4, confirms its complete 1,103-frame duration and reports no clipping/headroom issue. Detailed loudness and private input/props hashes are retained locally.

A short Remotion integration render using the saved sound-enabled props also completed and its audio stream decoded successfully. The encoded visual bitstream of the full review is identical to the preceding complete visual cut. Caption and scene timing are unchanged. No new silent-film render is presented as audio evidence; the complete audible review is supplied in Alex's chat.

**Listening coverage:** sound balance, musical taste, event sync by ear and speech intelligibility still require human listening. These were not independently verified aurally in this pass. Technical checks do not prove a good soundtrack, fix voice likeness or close the reference-led animation gap. Final voice/caption/whole-film acceptance and publication remain separate.

## Reproduce

Follow the README's optional `requirements-audio.txt` environment setup and run `scripts/build_sound_design.py mix` against the exact private narration and episode props, using the tracked M1 sound cue sheet. Use a new output filename; existing takes are protected. The implemented `--stage-for-remotion` option writes private props pointing to the complete mixed WAV in a Git-ignored staging folder. The final staged mix was verified byte-identical to the mix used in the review MP4, so a repeat render can use sound-enabled inputs. Alternatively, mux the mixed WAV onto the unchanged encoded visual stream. Review the complete audible result at 1× before final approval.
