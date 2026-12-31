# Narrative building blocks

Use this at story selection, script handoff, rough cut and export. The Director owns how the viewer comes to understand the story. Sam owns the words and their intended meaning. Research owns what the evidence can establish. The editor and Viewer return what actually came across.

## Choose a shape

Write the audience's opening assumption and the answer they should be able to explain. Decide how much proof the answer needs. Use these paths as starting points. Combine functions, change their order, return to a question or omit any unearned step. No minimum beat count, mandatory twist, timed rehook or requirement for a new shot per beat.

- **Short-form** · Hook → Setup → Tension → Development → Reveal → Payoff → Optional callback. Resolve one question. Each detour must help answer it. A clear answer up front can make “how?” the hook. If two examples prove the same point, keep the stronger one.
- **Long-form** · Cold open → Central question → Setup & stakes → Development → Turning point → Complication → Climax → Resolution → Reflection. Use the central question to select multiple related discoveries. Give chapters their own evidence, conclusions and breathing room. Remove chapters whose absence would change nothing. Do not lengthen a Short by repeating its premise.
- **Inside a longer story** · Question → Evidence → Discovery → Implication → Next question. State the local answer when earned. The consequence should motivate the next inquiry. End the last arc by resolving the central question or stating what remains unknown. A chapter can contain many scenes. Intercut arcs if the audience can still track both.

### Pick the right test for the story

| Archetype | What to follow | What earns the ending |
| --- | --- | --- |
| Hidden mechanism · business models and economics | A specific payment, obligation or constraint. Follow it through real records. | The viewer can explain who benefits, how, and under what condition. |
| Transformation · people or companies | A starting constraint, a decision, the trade-off and a changed outcome. Compare the same subject before and after. | Show what changed because of the decision. Separate luck and background trends from supported causation. |
| Investigation · news or mystery | A testable question, competing explanations and the strongest confirming or conflicting record. | Explain what the evidence rules out and what is unresolved. A false culprit adds no value. |
| Counterintuitive insight | A plausible belief and one fair comparison that challenges it. | Replace the belief with a more accurate explanation, including dates, units and exceptions. |

Combine lenses when useful. Pick the one that determines the ending.

### Choose functions by need

| Building block | Use when | Direct or challenge |
| --- | --- | --- |
| Hook / cold open | The viewer needs a reason to care. | Start with the distinctive action, contradiction or consequence. Does the first picture earn the first line? |
| Promise / central question | The audience needs to know what they will understand. | State or imply one honest promise. Point to where it is paid off. |
| Setup | A missing fact would make the next event confusing. | Establish just the actor, baseline and necessary context. |
| Stakes | The consequence feels abstract. | Show who stands to gain or lose what. |
| Disruption | Something changes the initial conditions. | Show a supported before and after. |
| Curiosity gap | A specific question remains after the evidence. | Name what is unknown. Give known answers promptly. |
| Tension | A real obstacle prevents the desired outcome. | Make the constraint visible. Music or delay alone cannot supply it. |
| Development | The viewer needs to follow a decision or process. | Advance one causal step. Cut repetitions. |
| Evidence | A claim needs support. | Prefer primary records or authentic activity. Match units, scope and dates. |
| Explanation | The viewer sees a fact but cannot infer its significance. | Demonstrate the link with an object or an accurate graphic. |
| Mini-payoff | One part of the central question is now answerable. | Give the local answer and let it register. |
| Rehook | A finding creates a fresh question. | Let that consequence pull us forward. Skip empty teasers. |
| Complication | A new fact limits a proposed explanation. | Preserve the exception even when it weakens the headline. |
| Turning point | Evidence changes the direction of inquiry. | Show the decision or record that changed our mind. |
| Reveal | A supported answer becomes clear. | Let speech and visible proof meet. Avoid leaking the answer unintentionally. |
| Climax | The decisive test or choice arrives. | Give the strongest evidence enough screen time. |
| Payoff / resolution | The promised question can be answered. | Show the consequence and remaining limits. |
| Reflection | The result changes how we understand the subject. | Stay inside the evidence. Cut a generic moral. |
| Callback | An earlier object or line now means something different. | Return only if the contrast adds meaning. |

## Direct from the existing episode

1. **Copy → Director.** Read Sam's `writing.question`, `answer`, `boundary` and `references`. Preserve each scene's stable `id`, `copy.role`, `job`, `picture`, delivery notes and exact words. Ask what would be lost if the scene went away. If the answer is nothing, propose a cut or merge. Return factual gaps to research and proposed wording, qualification or promise changes to Sam. Record the decision in the existing handoff before retiming.
2. **Director → editor.** Add `writing.narrative` with `format` (short or long) and a free-text `archetype`. For long-form add ordered `arcs` with stable `id`, `question`, `discovery` and `implication`. The next arc supplies the next question. Use the beats for evidence. Introduce arcs in list order. Returning to an earlier one is fine.
3. **Map the read.** Add `beats` to each narrated scene in spoken order. Give each a unique `id` and a short verbatim `cue` occurring once in that scene. A cue locates meaning, never a measured timestamp. For long-form identify its `arc`. A single continuous shot can carry several beats. Link additional silent actions, inserts and holds to their parent beat in the shot rows. Never add filler narration to satisfy the map.
4. **Explain each choice.** Name the `function` in your own words, what viewers `learn` that they did not know before, and the `evidence` (source locator and limit, or say what is illustrative). Choose one strong `anchor` from real footage, a photo, document, recognizable object or explanatory graphic. State `composition` and where to look, `pace` and what deserves a hold, `motion` or stillness and why, and `captions` with the exact emphasis or reason for neutrality. The strongest image may already say enough. Never turn a stressed word into an automatic accent.
5. **Connect the cut.** Set `next` to the following beat ID, or JSON `null` at the end. Use `bridge` to explain why it follows and how the eye, sound or question crosses the cut. The previous beat's bridge supplies the incoming connection. Explain why the ending stops. Reuse IDs in existing shot rows, ticket notes, caption decisions and timeline markers. Do not add unsupported fields to ticket schemas.

### Run and review

Use [the Short](../../../examples/narrative-short.json) and [the condensed multi-arc example](../../../examples/narrative-long.json) for working field examples. Both are fictional. The latter demonstrates structure, not a feature-length script.

```sh
python scripts/prepare_copy.py examples/narrative-short.json --require-narrative --out out/short-review
python scripts/prepare_copy.py examples/narrative-long.json --require-narrative --out out/long-review
```

Open **Director review** inside each scene in `read.html` or read the continuous map in `read.md`. The spoken track excludes all notes. Older and early copy-only reads still work. Use the flag at director handoff. A supplied map is checked even without the flag. Code checks completeness, cue order and links. Editorial judgment remains with the Director.

- **Before building**, read only the scene jobs and discoveries. Can each transition be explained with a cause, consequence or necessary context? Compare the promise with the last answer. For long-form, remove a chapter mentally. If the conclusion survives unchanged, tighten or merge it. Challenge unsupported suspense and missing qualifiers.
- **On the rough cut**, compare each planned beat with what a fresh viewer can infer at that point. Check picture without sound, then the read alone. If speech, movement and captions compete, choose one lead. Correct misleading inserts, premature reveals and aimless holds. Log a timestamp and **keep / tighten / merge / move / cut / rewrite** with one reason for each scene in the existing shot rows.
- **At export**, watch the full cut at 1× with sound at delivery size. Ask the viewer for the answer and its evidence without prompting. For each long-form arc, ask what changed and why the next question followed. Compare their account with Sam's intended meaning. Record actual times and remaining gaps. After revisions recheck the affected cue, both neighboring joins and the ending. A text pass cannot certify a screening.
