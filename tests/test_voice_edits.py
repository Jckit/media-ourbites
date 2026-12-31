import hashlib
import json
from pathlib import Path
import tempfile
import unittest
import wave

from scripts.assemble_voice_edits import assemble, check_continuity


class EditTest(unittest.TestCase):
    def test_interrupted_delivery(self):
        spec = dict(continuous=[dict(take='read', start=4, end=9, reason='one comparison')],
                    cuts=[['read', 1, 6, 0], ['pickup', 0, 2, 0], ['read', 6, 10, 0]])
        with self.assertRaisesRegex(ValueError, 'one comparison'):
            check_continuity(spec)
        spec['cuts'] = [['read', 1, 10, 0]]
        check_continuity(spec)

    def test_exact_handles_and_pause(self):
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work)
            source = folder / 'source.wav'
            with wave.open(str(source), 'wb') as f:
                f.setparams((1, 3, 48000, 0, 'NONE', 'not compressed'))
                f.writeframes(bytes(range(144)))
            spec = dict(sources={'a': [str(source), hashlib.sha256(source.read_bytes()).hexdigest()]},
                        cuts=[['a', .0005, .001, .001], ['a', 0, .0005, 0]])
            plan, read = folder / 'plan.json', folder / 'read.wav'
            plan.write_text(json.dumps(spec))
            sha = assemble(plan, read)
            self.assertEqual(sha, hashlib.sha256(read.read_bytes()).hexdigest())
            self.assertEqual(json.loads(read.with_suffix('.cuts.json').read_text())['cuts'][1]['destination'], 72)
            with wave.open(str(read)) as f:
                self.assertEqual(f.readframes(96), bytes(range(72,144))+bytes(144)+bytes(range(72)))
            source.write_bytes(b'changed take')
            with self.assertRaisesRegex(ValueError, 'Different performance'):
                assemble(plan, read)
            self.assertEqual(sha, hashlib.sha256(read.read_bytes()).hexdigest())
