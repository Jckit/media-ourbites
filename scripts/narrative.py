"""Check the copy-to-edit handoff. No prescribed story order or quality score."""
import re


def _text(item, field, where):
    value = item.get(field) if isinstance(item, dict) else None
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{where}: missing narrative {field}")
    return value.strip()


def _arcs(plan):
    form = _text(plan, "format", "story")
    if form not in ("short", "long"):
        raise ValueError("Narrative format must be short or long")
    items = plan.get("arcs", [])
    if not isinstance(items, list):
        raise ValueError("Expected a list of narrative arcs")
    if form == "short" and items:
        raise ValueError("Use the central question for a Short, without chapter arcs")
    if form == "long" and len(items) < 2:
        raise ValueError("Long-form needs at least two related questions")
    arcs = {}
    questions = set()
    for item in items:
        key = _text(item, "id", "arc")
        question = _text(item, "question", key)
        if key in arcs or question.casefold() in questions:
            raise ValueError(f"{key}: repeated arc ID or question")
        questions.add(question.casefold())
        arcs[key] = (question, _text(item, "discovery", key), _text(item, "implication", key))
    return arcs


def narrative_review(episode, *, required=False):
    """Return review notes by scene. Existing undirected reads stay unchanged."""
    writing = episode["writing"]
    scenes = episode["scenes"]
    if "narrative" not in writing:
        if required or any("beats" in s for s in scenes):
            raise ValueError("Supply writing.narrative for the director handoff")
        return {}
    plan = writing["narrative"]
    arcs = _arcs(plan)
    archetype = _text(plan, "archetype", "story")
    ordered = []
    ids = set()
    used_arcs = {}
    for scene in scenes:
        key = scene["id"]
        beats = scene.get("beats")
        if not isinstance(beats, list) or not beats:
            raise ValueError(f"{key}: every scene needs a narrative beat")
        last = -1
        for beat in beats:
            name = _text(beat, "id", key)
            if name in ids:
                raise ValueError(f"{key}: repeated beat {name}")
            ids.add(name)
            cue = _text(beat, "cue", name)
            matches = list(re.finditer(r"(?<!\w)" + re.escape(cue) + r"(?!\w)", scene["narration"]))
            if len(matches) != 1 or matches[0].start() <= last:
                raise ValueError(f"{name}: cue must occur once, in spoken order in {key}")
            last = matches[0].start()
            if arcs:
                arc = _text(beat, "arc", name)
                if arc not in arcs:
                    raise ValueError(f"{name}: unknown arc {arc}")
                used_arcs[arc] = None
            elif "arc" in beat:
                raise ValueError(f"{name}: no chapter arcs in short format")
            ordered.append((scene, name, beat))
    if not ordered or list(used_arcs) != list(arcs):
        raise ValueError("Cover every arc in order of first appearance")
    questions = [values[0] for values in arcs.values()] + [writing["question"]]
    next_questions = dict(zip(arcs, questions[1:]))
    review = {}
    previous = "Opening"
    for i, (scene, name, beat) in enumerate(ordered):
        after = ordered[i + 1][1] if i + 1 < len(ordered) else None
        if "next" not in beat or beat["next"] != after:
            raise ValueError(f"{name}: revisit bridge after edit, expected next {after!r}")
        rows = review.setdefault(scene["id"], [])
        if not i:
            rows.extend([("Story", f"{plan['format']} · {archetype}"),
                         ("Question", writing["question"]), ("Promise to check", writing["answer"])])
        if i == 0 or ordered[i - 1][0] is not scene:
            rows.append(("Why this scene", scene["copy"]["job"]))
        if arcs and (i == 0 or ordered[i - 1][2]["arc"].strip() != beat["arc"].strip()):
            arc = beat["arc"].strip()
            question, discovery, implication = arcs[arc]
            link = "Resolve central question" if arc == next(reversed(arcs)) else "Next question"
            rows.extend([("Arc " + arc, question), ("Discovery", discovery),
                         ("Implication", implication), (link, next_questions[arc])])
        rows.append((f"{previous} → {name} → {after or 'End'}", beat["cue"]))
        for field in ("function", "learn", "evidence", "anchor", "composition",
                      "pace", "motion", "captions", "bridge"):
            rows.append((field.capitalize(), _text(beat, field, name)))
        previous = name
    return review
