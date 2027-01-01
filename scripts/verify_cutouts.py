"""Verify the actual local bytes behind a director's original-photo cutouts."""
import argparse
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image


def verified_file(root, name, digest):
    if not isinstance(name, str) or not name or '\\' in name or ':' in name or '..' in name.split('/'):
        raise ValueError(f'Expected a relative asset path: {name}')
    path = (root / name).resolve()
    if Path(name).is_absolute() or not path.is_relative_to(root.resolve()) or not path.is_file():
        raise ValueError(f'Invalid or missing local file: {name}')
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f'Source changed: {name}. Director must recheck the crop and treatment.')
    return path


def valid_number(value):
    return type(value) in (float, int) and math.isfinite(value) and value >= 0


def verify_cutouts(art, public):
    """Only for photographic layers, not a screenshot used as documentary evidence."""
    if not isinstance(art, dict) or not art:
        raise ValueError('Missing cutout decisions')
    for key, spec in art.items():
        name = spec['file']
        if (spec.get('sourceKind') != 'original' or not spec.get('source', '').strip()
                or not spec.get('direction', '').strip() or not spec.get('path', '').strip()
                or re.search(r'(screenshot|screen[-_ ]?grab|clipboard|thumbnail|preview)', name, re.I)):
            raise ValueError(f'{key}: choose an identified original and direct the treatment')
        path = verified_file(public, name, spec['sha256'])
        with Image.open(path) as image:
            if list(image.size) != spec['native'] or image.getexif().get(274, 1) != 1:
                raise ValueError(f'{key}: check original dimensions and orientation')
            width, height = image.size
            image.load()
        x, y, w, h = spec['crop']
        if (any(type(n) is not int for n in (x, y, w, h))
                or min(x, y) < 0 or min(w, h) <= 0 or x + w > width or y + h > height):
            raise ValueError(f'{key}: invalid native crop')
        grade = spec.get('grade')
        if (not isinstance(grade, list) or len(grade) != 3 or not all(map(valid_number, grade))
                or not valid_number(spec.get('rim'))):
            raise ValueError(f'{key}: check grade and rim')
        if not valid_number(spec.get('maxWidth')) or not 0 < spec['maxWidth'] <= w:
            raise ValueError(f'{key}: crop will be enlarged at maximum delivery size')
        print(f'{key}: {width}x{height}, crop {w}x{h}, maximum {spec["maxWidth"]}px wide')


def proof_sheet(art, public, output):
    """Render a private full-scale edge check using the production cutout component."""
    root = Path(__file__).resolve().parents[1]
    if (output.suffix.lower() != '.png' or output.exists()
            or not output.resolve().is_relative_to((root / 'out').resolve())):
        raise ValueError('Choose a new PNG under out/ for this private proof')
    output.parent.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory(dir=output.parent, ignore_cleanup_errors=True) as folder:
        work = Path(folder).resolve()
        props = work / 'art.json'
        props.write_text(json.dumps(art), encoding='utf-8')
        for spec in art.values():
            source = verified_file(public, spec['file'], spec['sha256'])
            target = work / 'public' / spec['file']
            target.parent.mkdir(exist_ok=True, parents=True)
            shutil.copyfile(source, target)
        env = dict(os.environ, TEMP=str(work), TMP=str(work), TMPDIR=str(work))
        subprocess.run([
            'node', 'node_modules/@remotion/cli/remotion-cli.js', 'still',
            'src/cutout-proof.tsx', 'Cutouts', str(output.resolve()), '--log=error',
            f'--props={props}', f'--public-dir={work / "public"}',
        ], cwd=root, env=env, check=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('--public', type=Path, default=Path('public'))
    parser.add_argument('--proof', type=Path, help='Optional light/dark proof PNG under out/')
    args = parser.parse_args()
    manifest = json.loads(args.manifest.read_text(encoding='utf-8'))
    verify_cutouts(manifest, args.public)
    if args.proof:
        proof_sheet(manifest, args.public, args.proof)
