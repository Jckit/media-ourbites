"""Compile an episode's spoken copy and optional local performance audition."""
import argparse
import hashlib
from html import escape
import json
from pathlib import Path
import re
import subprocess
import sys

if __package__:
    from .narrative import narrative_review
    from .generate_lead_voice import PROCESSING_KEYS, ROOT, join_sections, narration_sections
else:
    from narrative import narrative_review
    from generate_lead_voice import PROCESSING_KEYS, ROOT, join_sections, narration_sections


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def required(obj, key):
    value = obj.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Missing copy field {key}")
    return value.strip()


def stress_match(sentence, stress):
    matches = list(re.finditer(r"(?<![\w'-])" + re.escape(stress) + r"(?![\w'-])", sentence))
    if len(matches) != 1:
        raise ValueError(f"Stress phrase must match exactly once in {sentence!r}")
    return matches[0]


def opening_review(episode, first_line):
    """Review candidates without allowing alternate copy into the voice track."""
    writing = episode["writing"]
    if "openings" not in writing:
        return []
    choices = writing["openings"]
    if not isinstance(choices, list) or not choices:
        raise ValueError("Provide opening candidates or omit openings")
    notes, seen = [], set()
    for item in choices:
        if not isinstance(item, dict):
            raise ValueError("Expected an opening with a line, picture, source and reason")
        line = required(item, "line")
        if line in seen:
            raise ValueError("Duplicate opening line")
        seen.add(line)
        source = required(item, "source")
        if source not in writing["references"]:
            raise ValueError("Link each opening to an entry in writing.references")
        label = "In the cut" if line == first_line else "Alternative"
        notes.append((label, line, required(item, "picture"), required(item, "reason"), source))
    if first_line not in seen:
        raise ValueError("Refresh the opening review to match the first spoken sentence")
    return notes


def compile_read(episode, *, require_narrative=False):
    writing = episode["writing"]
    question, answer = required(writing, "question"), required(writing, "answer")
    references = writing["references"]
    if not isinstance(references, list) or not references or any(
        not isinstance(ref, str) or not ref.strip() for ref in references
    ):
        raise ValueError("Record the transcript or source passage and locator")
    md = ["# " + required(episode, "title"), "", "## The question", "", question, "",
          "## The payoff", "", answer, "", required(writing, "boundary"), "",
          "## Read aloud", "", "Bold marks intended stress. Gaps are added before processing. "
          "Read only the quoted lines.", ""]
    lines, ids = [], set()
    for scene in episode["scenes"]:
        key, copy = required(scene, "id"), scene["copy"]
        if key in ids:
            raise ValueError(f"Repeated scene {key}")
        ids.add(key)
        text = required(scene, "narration")
        if re.search(r"[*_<>|\[\]]|https?://", text):
            raise ValueError(f"{key}: keep markup and directions out of narration")
        sentences = narration_sections(text, 28, 1)
        if len(sentences) != len(copy["delivery"]):
            raise ValueError(f"{key}: check sentence count against delivery")
        md.extend([f"### {key} · {required(copy, 'role')}", "", required(copy, "job"), ""])
        for sentence, cue in zip(sentences, copy["delivery"]):
            stress = required(cue, "stress")
            m = stress_match(sentence, stress)
            ms, direction = cue["pause_ms"], required(cue, "read")
            if type(ms) is not int or not 0 <= ms <= 1000:
                raise ValueError(f"{key}: pause must be 0–1000 ms")
            print_line = sentence[:m.start()] + "**" + stress + "**" + sentence[m.end():]
            md.extend(["> " + print_line, "", f"{direction} · {ms} ms", ""])
            lines.append(dict(scene=key, text=sentence, stress=stress, read=direction, pause_ms=ms))
        md.extend(["*Picture cue*  " + required(copy, "picture"), ""])
    if not lines or lines[-1]["pause_ms"]:
        raise ValueError("End on a spoken line with zero added pause")
    options = opening_review(episode, lines[0]["text"])
    if options:
        md.extend(["## Opening comparison", ""])
        for label, line, picture, reason, source in options:
            md.extend([f"**{label}** · {line}", "", picture, "", reason, "", source, ""])
    review = narrative_review(episode, required=require_narrative)
    if review:
        md.extend(["## Director review · planned beats", ""])
        for scene, notes in review.items():
            md.extend([f"### {scene}", ""])
            md.extend(f"- **{label}** · {value}" for label, value in notes)
            md.append("")
    md.extend(["## Writing references", "", *["- " + ref for ref in references]])
    return lines, "\n".join(md) + "\n"


def match_takes(lines, folders, preset):
    # Allow a later pickup only when the actual generated sentence matches.
    sources = {}
    for folder in folders:
        receipt = load(folder / "generation.json")
        if receipt["preset"] != preset:
            raise ValueError(f"Voice preset changed since {folder.name}")
        for i, text in enumerate(receipt["sections"], 1):
            sources[text] = folder / f"{i:03}.wav"
    paths = []
    for line in lines:
        path = sources.get(line["text"])
        if not path or not path.is_file():
            raise ValueError("Missing or stale take for " + line["text"])
        paths.append(path)
    return paths


def check_durations(lines, times):
    """Flag likely synthetic tails. This cannot assess articulation or emphasis."""
    for line, timing in zip(lines, times):
        seconds = timing["end_seconds"] - timing["start_seconds"]
        if seconds > 1.5 + .65 * len(line["text"].split()):
            raise ValueError(f"Inspect long take {timing['section']} ({seconds:.2f}s) "
                             f"for noise or extra speech: {line['text']}")


def audition(lines, folders, out, ffmpeg):
    preset = load(ROOT / "auditions/selected-voice.json")
    takes = match_takes(lines, folders, preset)
    raw, final = out / "read.raw.wav", out / "read.wav"
    pauses = [line["pause_ms"] for line in lines[:-1]]
    times = join_sections(takes, raw, pauses)
    check_durations(lines, times)
    cmd = [sys.executable, str(ROOT / "scripts/generate_qwen_voice.py"), "--raw-input", str(raw),
           "--output", str(final), "--ffmpeg", ffmpeg, "--processing", preset.get("processing_profile", "selected")]
    for key in PROCESSING_KEYS:
        cmd.extend(["--" + key.replace("_", "-"), str(preset[key])])
    subprocess.run(cmd, check=True)
    for line, take, timing in zip(lines, takes, times):
        line.update(source=take.parent.name + "/" + take.name,
                    sha256=hashlib.sha256(take.read_bytes()).hexdigest(), raw_section=timing)
    return hashlib.sha256(final.read_bytes()).hexdigest()


def reading_page(episode, lines, has_audio):
    """Keep the rehearsal local. No fake word timings or embedded audio copies."""
    title = escape(episode["title"])
    player = '<audio controls preload="metadata" src="read.wav"></audio>' if has_audio else ""
    rows = []
    options = opening_review(episode, lines[0]["text"])
    if options:
        rows.append("<details><summary>Opening comparison</summary><dl>")
        for label, line, picture, reason, source in options:
            rows.append(f"<dt>{label} · {escape(line)}</dt><dd>{escape(picture)}<br>"
                        f"{escape(reason)}<br><small>{escape(source)}</small></dd>")
        rows.append("</dl></details>")
    review = narrative_review(episode)
    position = 0
    for i, scene in enumerate(episode["scenes"], 1):
        copy = scene["copy"]
        rows.append(f'<section><h2>{i:02} &nbsp; {escape(copy["role"])}</h2>')
        for _ in copy["delivery"]:
            line = lines[position]
            position += 1
            text, stress = line["text"], line["stress"]
            match = stress_match(text, stress)
            marked = escape(text[:match.start()]) + "<b>" + escape(stress) + "</b>" + escape(text[match.end():])
            gap = f' · +{line["pause_ms"]} ms' if line["pause_ms"] else ""
            rows.append(f'<div><p>{marked}</p><aside>{escape(line["read"])}{gap}</aside></div>')
        rows.append(f'<footer>{escape(copy["picture"])}</footer>')
        if review:
            rows.append('<details><summary>Director review · planned beats</summary><dl>')
            for label, value in review[scene["id"]]:
                rows.append(f'<dt>{escape(label)}</dt><dd>{escape(value)}</dd>')
            rows.append('</dl></details>')
        rows.append('</section>')
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Ourbites</title>
<style>
*{{box-sizing:border-box}} body{{margin:0 auto;max-width:980px;background:#faf6ed;color:#102e30;padding:0 5% 5rem;font:16px/1.5 system-ui}}
header{{position:sticky;top:0;background:#faf6ed;border-bottom:2px solid;padding:18px 0 12px}}
nav,div{{display:flex;align-items:center;justify-content:space-between;gap:24px}}
label,input{{cursor:pointer}} input{{accent-color:#105749}} audio{{width:100%;height:38px;margin-top:12px}}
h1,p{{font-family:Georgia,serif;font-weight:400}} h1{{font-size:clamp(38px,7vw,72px);line-height:1.04;margin-bottom:12px}}
h2,strong{{font:700 13px/1.5 system-ui;text-transform:uppercase;letter-spacing:2px}} h2{{color:#87501d}}
section{{margin-top:32px;padding-bottom:24px;border-bottom:1px solid #bbb6a9}}
p{{font-size:clamp(23px,3vw,31px);line-height:1.28;margin:10px 0}} b{{background:linear-gradient(transparent 65%,#f6d18b 65%)}}
aside{{flex:0 0 30%;font-size:14px;color:#395757}} footer{{margin-top:12px;font-style:italic;color:#526061}}
summary{{cursor:pointer;font-weight:650;margin-top:16px}} dt{{font-weight:650;color:#87501d}}
dd{{margin:0 0 10px;overflow-wrap:anywhere}}
body:has(input:not(:checked)) :is(aside,footer,details){{display:none}}
@media(max-width:680px){{div{{display:block;margin-bottom:20px}}strong{{font-size:11px}}}}
</style><header><nav><strong>Ourbites · Copy review</strong>
<label><input type="checkbox" checked> Direction</label></nav>{player}</header>
<main><h1>{title}</h1>{escape(episode["writing"]["boundary"])}
<br><small>Bold marks intended stress. Gaps are added before voice processing.</small>
{"".join(rows)}</main></html>"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("episode", type=Path)
    parser.add_argument("--out", type=Path, required=True, help="Fresh local audition directory")
    parser.add_argument("--require-narrative", action="store_true",
                        help="Require a complete copy-to-director beat handoff")
    parser.add_argument("--takes", nargs="+", type=Path, help="Local .sections directories, oldest first")
    parser.add_argument("--ffmpeg", default="ffmpeg")
    args = parser.parse_args()
    try:
        episode = load(args.episode)
        lines, md = compile_read(episode, require_narrative=args.require_narrative)
        out = args.out.resolve()
        if not out.is_relative_to((ROOT / "out").resolve()):
            raise ValueError("Keep the working files under ignored out/")
        out.mkdir(parents=True, exist_ok=False)
        script = "\n\n".join(line["text"] for line in lines) + "\n"
        (out / "narration.txt").write_text(script, encoding="utf-8")
        (out / "read.md").write_text(md, encoding="utf-8")
        record = {"status": "draft", "timing": "Raw joins only. Align the final audio before video.", "lines": lines}
        if args.takes:
            record["audio_sha256"] = audition(lines, args.takes, out, args.ffmpeg)
        (out / "delivery.json").write_text(json.dumps(record, indent=2)+"\n", encoding="utf-8")
        (out / "read.html").write_text(reading_page(episode, lines, bool(args.takes)), encoding="utf-8")
        print(f"{len(lines)} lines, {len(script.split())} words, {out}")
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
