"""Build editable reel direction and matching subtitles from a measured word clock."""
import argparse
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / 'styles/captions.json'
WEAK_END = {'a', 'an', 'and', 'at', 'for', 'in', 'of', 'the', 'to', 'its', 'by'}
UNITS = {'million', 'billion', 'trillion', 'percent', 'years', 'shares'}


def phrase_units(words):
    """Suggest editable name and amount spans. Never infer which ones deserve color."""
    units = []
    leads = WEAK_END | {'when', 'then', 'but', 'so', 'as', 'from', 'how', 'why', 'was',
                        'did', 'is', 'this', 'that', 'meet', 'before', 'after', 'with'}
    for i in range(1, len(words)):
        a, b = words[i-1], words[i]
        x, y = a['text'], b['text']
        if (not x or not y or a['lineId'] != b['lineId'] or b['startSourceSeconds']-a['endSourceSeconds'] > .35
                or re.search(r'[.!?,:;]$', x)):
            continue
        name = (x[0].isupper() and y[0].isupper() and x.lower() not in leads
                and y.lower() not in leads)
        amount = (re.fullmatch(r'[$£€]?\d[\d,.]*', x)
                  and y.lower().rstrip('.,?!') in UNITS | {'bucks', 'dollars', 'times'})
        if name or amount:
            if units and units[-1]['at'] + len(units[-1]['quote'].split()) == i:
                units[-1]['quote'] += ' ' + y
            else:
                units.append(dict(at=i-1, quote=x+' '+y))
    return units


def unit_boundaries(words, units):
    """Internal word boundaries that cannot split either a row or a treatment."""
    protected = set()
    for unit in units:
        at, quote = unit['at'], unit['quote']
        if type(at) is not int or not isinstance(quote, str):
            raise ValueError(f'Invalid caption unit {unit}')
        end = at + len(quote.split())
        if (at < 0 or end-at < 2 or end > len(words)
                or quote != ' '.join(w['text'] for w in words[at:end])):
            raise ValueError(f'Stale caption unit {quote}')
        protected.update(range(at+1, end))
    return protected


def layout(words, style, font, protected=()):
    """Minimize short flashes and awkward breaks within each spoken phrase."""
    for key in ('maxWidth', 'maxCharacters', 'maxPhraseMs', 'fontSize'):
        if type(style[key]) is not int or style[key] <= 0:
            raise ValueError(f'Invalid {key}')
    if style['holdMs'] < 0 or style['gapMs'] < 0 or style['strokeWidth'] < 0:
        raise ValueError('Negative hold, gap or stroke')
    if not words:
        raise ValueError('Empty word clock')
    for i, word in enumerate(words):
        start, end = word['startSourceSeconds'], word['endSourceSeconds']
        if not word['text'].strip() or not 0 <= start < end or (i and start <= words[i-1]['startSourceSeconds']):
            raise ValueError(f'Invalid measured word {i}')
    n = len(words)
    costs = [float('inf')] * n + [0]
    ends = {}
    for i in reversed(range(n)):
        start = words[i]['startSourceSeconds']
        for j in range(i, n):
            word = words[j]
            if j > i:
                prev = words[j-1]
                gap = word['startSourceSeconds'] - prev['endSourceSeconds']
                if (prev['lineId'] != word['lineId'] or gap * 1000 > style['gapMs']
                        or re.search(r'[.?!]$', prev['text'])):
                    break
            text = ' '.join(w['text'] for w in words[i:j+1])
            duration = (word['endSourceSeconds'] - start) * 1000
            left, _, right, _ = font.getbbox(text, stroke_width=style['strokeWidth'])
            if len(text) > style['maxCharacters'] or right-left > style['maxWidth']:
                break
            # Keep a short lead-in with a long spoken amount to avoid flashing
            # a two-word page. Its digits still appear only at their own onset.
            short_lead = (j-i <= 2 and word['text'].startswith('$') and
                          word['startSourceSeconds'] - start <= .45)
            if j > i and duration > style['maxPhraseMs'] and not (
                    short_lead or (j == i+1 and words[i]['text'].lower() in WEAK_END and re.search(r'\d',word['text']))):
                break
            if j+1 in protected:
                continue
            penalty = 1 + max(0, 650-duration)/350 + (i == j)
            if j+1 < n and word['lineId'] == words[j+1]['lineId']:
                if word['text'].lower() in WEAK_END:
                    penalty += 1.6
                if re.search(r'\d',word['text']) and words[j+1]['text'].lower().rstrip('.,') in UNITS:
                    penalty += 5
                if word['text'][0].isupper() and words[j+1]['text'][0].isupper() and not words[j+1]['text'].endswith(','):
                    penalty += 4
                if words[j+1]['text'].lower().rstrip('.,') in UNITS:
                    penalty += 2
            if penalty + costs[j+1] < costs[i]:
                costs[i] = penalty + costs[j+1]
                ends[i] = (j+1, text, right-left)
        if i not in ends and not protected:
            raise ValueError(f"Cannot fit {words[i]['text']!r} intact. Adjust the caption template.")
    if 0 not in ends:
        raise ValueError('Cannot fit caption units. Review the grouping or template.')
    pages = []
    i = 0
    while i < n:
        end, text, width = ends[i]
        start_ms = round(words[i]['startSourceSeconds']*1000)
        end_ms = round(words[end-1]['endSourceSeconds']*1000) + style['holdMs']
        if end < n:
            end_ms = min(end_ms, round(words[end]['startSourceSeconds']*1000))
        if end_ms <= start_ms:
            raise ValueError('Caption has no display time')
        pages.append(dict(first=i, count=end-i, width=width, text=text, startMs=start_ms, endMs=end_ms,
                          timestampMs=None, confidence=None))
        i = end
    return pages


def stamp(ms):
    minutes, rem = divmod(ms, 60000)
    return f'{minutes//60:02}:{minutes%60:02}:{rem//1000:02},{rem%1000:03}'


def write_srt(path, cues):
    rows = []
    for i, (start, end, text) in enumerate(cues, 1):
        if end <= start:
            raise ValueError(f'Caption {i} has no display time at SRT precision')
        rows.append(f'{i}\n{stamp(start)} --> {stamp(end)}\n{text}\n')
    path.write_text('\n'.join(rows), encoding='utf-8')


def word_reveals(pages, words):
    """Portable preview of the word reveals. An SRT player controls its own typography."""
    for page in pages:
        line = words[page['first']:page['first'] + page['count']]
        for i, word in enumerate(line):
            start = round(word['startSourceSeconds'] * 1000)
            end = round(line[i+1]['startSourceSeconds'] * 1000) if i+1 < len(line) else page['endMs']
            splits = page.get('rows', [])[1:]
            text = ''.join(('\n' if page['first'] + j in splits else ' ' if j else '') + w['text']
                           for j, w in enumerate(line[:i+1]))
            yield start, end, text


def directed_groups(words, edit, style):
    rows = edit["rows"]
    starts = [n for row in rows for n in row]
    if (not starts or starts[0] != 0 or any(type(n) is not int for n in starts)
            or starts != sorted(set(starts)) or starts[-1] >= len(words)):
        raise ValueError("Invalid caption row starts")
    protected = unit_boundaries(words, edit.get("units", []))
    if protected.intersection(starts):
        raise ValueError("Keep each caption unit on one row")
    used = set()
    for accent in edit["accents"]:
        i, quote = accent["at"], accent["quote"]
        if (type(i) is not int or not isinstance(quote, str)
                or accent.get("look") not in {"plain", "red", "green", "gold", "flourish", "money", "rise"}
                or type(accent.get("scale")) not in (int, float) or not .9 <= accent["scale"] <= 1.4):
            raise ValueError(f"Invalid directed accent {accent}")
        end = i + len(quote.split())
        if (i < 0 or not quote or any(i < n < end for n in starts)
                or quote != " ".join(w["text"] for w in words[i:end])
                or used.intersection(range(i, end))):
            raise ValueError(f"Stale, overlapping or split accent {quote}")
        if i in protected or end in protected:
            raise ValueError(f"Emphasize the complete caption unit around {quote}")
        used.update(range(i, end))
    result = []
    for pos, row in enumerate(rows):
        if len(row) not in (1, 2):
            raise ValueError("Use one or two rows")
        stop = rows[pos+1][0] if pos+1 < len(rows) else len(words)
        if any(words[i]["startSourceSeconds"] - words[i-1]["endSourceSeconds"] > .35
               for i in range(row[0]+1, stop)):
            raise ValueError(f"Split caption at pause near word {row[0]}")
        lines = [" ".join(w["text"] for w in words[a:b]) for a, b in zip(row, row[1:] + [stop])]
        if max(map(len, lines)) > style["maxCharacters"]:
            raise ValueError(f"Shorten caption near word {row[0]}")
        end = round(words[stop-1]["endSourceSeconds"] * 1000) + style["holdMs"]
        if stop < len(words):
            end = min(end, round(words[stop]["startSourceSeconds"] * 1000))
        result.append(dict(rows=row, first=row[0], count=stop-row[0], text="\n".join(lines), startMs=round(words[row[0]]["startSourceSeconds"]*1000),
                           endMs=end))
    return result


def check_director_beats(edit, groups):
    """Check coverage against the directed rows, leaving visual judgment to the director."""
    beats = edit.get("beats")
    if not isinstance(beats, list) or not beats:
        raise ValueError("Creative Director must choose caption emphasis or plain text for every beat")
    starts = [group["first"] for group in groups]
    cursor = 0
    for beat in beats:
        if not isinstance(beat, dict) or any(
                not isinstance(beat.get(k), str) or not beat[k].strip()
                for k in ("shot", "picture", "why")):
            raise ValueError("Each director beat needs a shot, picture action and reason")
        span = beat.get("groups")
        if (not isinstance(span, list) or not span or any(type(i) is not int for i in span)
                or span != starts[cursor:cursor + len(span)]):
            raise ValueError("List each caption group start once, in order, for " + beat["shot"])
        cursor += len(span)
        last = groups[cursor-1]
        stop = last["first"] + last["count"]
        styled = any(span[0] <= a["at"] < stop and (a["look"] != "plain" or a["scale"] != 1)
                     for a in edit["accents"])
        expected = "accent" if styled else "plain"
        if beat.get("choice") != expected:
            raise ValueError(f"{beat['shot']}: director choice conflicts with {expected} captions")
    if cursor != len(groups):
        raise ValueError(f"Missing director beat at caption group {starts[cursor]}")


def build(clock, output, srt, template=TEMPLATE, *, require_direction=False):
    from PIL import ImageFont

    style = json.loads(template.read_text(encoding='utf-8'))
    file = ROOT / 'public/ourbites-fonts' / style['fontFile']
    if hashlib.sha256(file.read_bytes()).hexdigest() != style['fontSha256']:
        raise ValueError('Caption font changed. Check the template and remeasure.')
    font = ImageFont.truetype(str(file), style['fontSize'], layout_engine=ImageFont.Layout.BASIC)
    words = clock['words']
    # New builds carry their direction inside captions.json so every existing
    # CaptionGraphic caller gets the same treatment. Keep prior exports usable.
    direction_file = output.with_name("caption-direction.json")
    fresh = not direction_file.exists()
    units = []
    if fresh:
        units = clock["captionUnits"] if "captionUnits" in clock else phrase_units(words)
    protected = unit_boundaries(words, units)
    pages = layout(words, style, font, protected)
    if fresh:
        draft = {"rows": [[page["first"]] for page in pages], "units": units,
                 "suggestions": [], "beats": [], "accents": []}
        for i in range(len(words)):
            if i in protected:
                continue
            end = i+1
            while end in protected:
                end += 1
            if any(w.get("semantic") == "emphasis" for w in words[i:end]):
                quote = " ".join(w["text"] for w in words[i:end])
                draft["suggestions"].append(dict(at=i, quote=quote))
        with direction_file.open("x", encoding="utf-8") as handle:
            json.dump(draft, handle, ensure_ascii=False, indent=2)
    edit = json.loads(direction_file.read_text(encoding="utf-8"))
    groups = directed_groups(words, edit, style)
    if require_direction:
        check_director_beats(edit, groups)
    # Private production notes and delivery hints do not belong in render props.
    pages[0]["direction"] = {k: edit[k] for k in ("rows", "units", "accents") if k in edit}
    output.write_text('[\n  ' + ',\n  '.join(json.dumps(p, ensure_ascii=False) for p in pages) + '\n]\n',
                      encoding='utf-8', newline='\n')
    write_srt(srt, ((p['startMs'], p['endMs'], p['text']) for p in groups))
    write_srt(srt.with_suffix('.words.srt'), word_reveals(groups, clock['words']))
    print(f"{len(groups)} directed groups, {len(edit['accents'])} accents. Check final ink bounds in the renderer.")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('clock', type=Path)
    parser.add_argument('--template', type=Path, default=TEMPLATE)
    parser.add_argument('--require-direction', action='store_true',
                        help='Check director choices against all caption groups before production')
    args = parser.parse_args()
    build(json.loads(args.clock.read_text(encoding='utf-8')), args.clock.with_name('captions.json'),
          args.clock.with_name('captions.srt'), args.template, require_direction=args.require_direction)
