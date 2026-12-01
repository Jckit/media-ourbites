# M1 music and SFX direction

**Owner:** Ourbites Creative Director, executed by Alex. **State:** complete review mix; human listening pending. Machine-readable cues: [m1-sound-cues.json](m1-sound-cues.json).

## Music brief and mix hierarchy

Original sparse 88 BPM electronic cue: soft chord pads, restrained plucks and low bass. No vocal samples, borrowed reference soundtrack, cash-register noises, meme hits or constant transition whooshes. It supports curiosity rather than selling excitement about a financial loss.

Narration stays foremost. Music fades in after the opening starts, ducks with 40ms lookahead and a 250ms release, and fades out for the closing thought. Keep the final voice/caption clock unchanged. The music/SFX stem and final audible cut must be listened to together, including number reads and the cash caveat.

## Effect cues

Times resolve from the supplied candidate's six-shot boundaries. The press uses the same normalized local clock as its graphics, so retiming the shot retains the print/landing relationship. Exact resolved times live in the private mix receipt.

| Visual event | Material / effect | In / tail | Level intention |
| --- | --- | --- | --- |
| Financing slip lifts from binder | Soft original paper rustle | Shot 1 + 0.30s / 0.48s | Small tactile cue beneath narration |
| Charge lettering appears | Restrained original tonal mark | Shot 2 + 2.80s / 0.18s | Quiet, before the spoken decimal amount |
| Press print stroke | Short original mechanical body/tap | Shot 3 at 18% / 0.19s | Support the mechanism without a dramatic impact |
| Sheet lands in ledger | Soft paper/wood landing | Shot 3 at 58% / 0.22s | Most distinct material cue; protect the cash explanation |
| Server rack starts operating | Low original fan/air texture | Shot 4 + 0.15s / 0.80s | Quiet background detail |
| Binder reveals profit question | Soft original page turn | Shot 5 + 1.50s / 0.42s | Small payoff handoff; leave the last thought clear |

## Asset and acceptance record

All music/SFX assets are authored procedurally inside this project from sine waves and seeded noise. `public/ourbites-audio/provenance.json` records their hashes and method; no external samples are used. These are review candidates, not an approved channel sonic identity. The sound helper verifies provenance, cue bounds, tails and narration duration before writing a new private mix.

Creative Director must supply music/SFX decisions for each new narrated draft. Production implements the timed mix; Viewer checks actual 1× playback for speech intelligibility, subtlety, event sync, clean tails and clipping. A technical pass does not replace Justin's final listening, voice, rights or release decision.
