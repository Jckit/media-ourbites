"""Report the primary picture on a zero-based edit clock. Classification is editorial."""
import argparse
import json
from pathlib import Path

TARGET = json.loads((Path(__file__).resolve().parents[1] / 'styles/documentary-mix.json').read_text())


def check_documentary_layers(layers, generated_assets, frames):
    """Audit the declared treatment. The export still needs a visual review."""
    seen, visible = set(), set()
    for item in layers:
        asset = item['asset']
        if asset not in generated_assets or item.get('style') != 'photorealistic':
            raise ValueError(f'Check generated source and photographic treatment for {asset}')
        if item.get('role') not in ('metaphor', 'example', 'prop') or not item.get('purpose', '').strip():
            raise ValueError(f'Generated material cannot establish a fact: {asset}')
        for start, end in item['ranges']:
            if type(start) is not int or type(end) is not int or not 0 <= start < end <= frames:
                raise ValueError(f'Invalid presence interval for {asset}')
            visible.update(range(start, end))
            seen.add(asset)
    if seen != set(generated_assets):
        raise ValueError('Record a visible interval for each generated layer')
    return len(visible)


def measure_mix(shots, frames, fps, target=None, *, generated_layers=None, generated_assets=None):
    target = TARGET if target is None else target
    if (not isinstance(target, dict) or target.keys() != TARGET.keys() or
            any(type(n) not in (int,float) or not 0 <= n <= 100 for n in target.values()) or
            abs(sum(target.values()) - 100) > 1e-6):
        raise ValueError('Expected a complete visual mix totaling 100 percent')
    if any(type(n) is not int or n <= 0 for n in (fps, frames)):
        raise ValueError('Expected positive integer frame count and frame rate')
    if not shots or shots[0]['start'] != 0:
        raise ValueError('Start at frame zero')
    counts = dict.fromkeys(TARGET, 0)
    rows, seen = [], set()
    generated_frames = 0
    for shot, after in zip(shots, shots[1:] + [{'start': frames}]):
        key, start, end, lead = shot['id'], shot['start'], after['start'], shot['lead']
        if not key or key in seen or lead not in counts:
            raise ValueError(f'Check shot ID and primary medium at {key}')
        if type(start) is not int or type(end) is not int or not start < end <= frames:
            raise ValueError(f'Out-of-order or out-of-range boundary at {key}')
        if lead == 'footage' and not shot.get('source'):
            raise ValueError(f'Identify the moving source for {key}')
        # A generated overlay can appear over a real photograph. Count the
        # interval once for presence without changing the primary picture.
        if 'generated' in shot:
            if not isinstance(shot['generated'], str) or not shot['generated'].strip():
                raise ValueError(f'Name the generated asset for {key}')
            generated_frames += end - start
        seen.add(key)
        counts[lead] += end - start
        rows.append({**shot, 'frames': end - start, 'endExclusive': end})
    if generated_layers is not None:
        generated_frames = check_documentary_layers(generated_layers, generated_assets, frames)
    return {
        'basis': 'Declared visual lead per interval. Check against the encoded picture.',
        'fps': fps, 'frames': frames, 'target': target,
        'percent': {k: round(n * 100 / frames, 2) for k, n in counts.items()},
        'seconds': {k: round(n / fps, 3) for k, n in counts.items()},
        'documentaryLeadPercent': round(sum(counts[k] for k in ('footage','photo','document')) * 100 / frames, 2),
        'declaredGeneratedPresence': {
            'frames': generated_frames, 'seconds': round(generated_frames / fps, 3),
            'percent': round(generated_frames * 100 / frames, 2),
        },
        'shots': rows,
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('edit', type=Path)
    parser.add_argument('--frames', type=int, required=True)
    args = parser.parse_args()
    edit = json.loads(args.edit.read_text(encoding='utf-8'))
    print(json.dumps(measure_mix(edit['shots'], args.frames, edit['fps'], edit.get('target'),
                                generated_layers=edit.get('generatedLayers'),
                                generated_assets=edit.get('generatedAssets')), indent=2))
