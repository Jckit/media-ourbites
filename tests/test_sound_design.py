"""Optional audio-environment checks; run with requirements-audio.txt installed."""
import importlib.util
import json
import unittest
from pathlib import Path

try:
    import numpy as np
except ImportError:
    np = None

ROOT = Path(__file__).resolve().parents[1]
if np is not None:
    spec = importlib.util.spec_from_file_location('sound_design', ROOT / 'scripts/build_sound_design.py')
    sound = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sound)


@unittest.skipIf(np is None, 'Install optional requirements-audio.txt for sound checks')
class SoundDesignTests(unittest.TestCase):
    def test_music_off_has_no_asset_dependency_and_is_exactly_silent(self):
        samples = sound.music_track({'enabled': False, 'asset': 'not-selected.wav'},
                                    4800, np.ones(4800), ROOT, {})
        self.assertEqual(samples.shape, (4800, 2))
        self.assertTrue(np.all(samples == 0))
        self.assertTrue(np.all(sound.music_track({}, 4800, np.ones(4800), ROOT, {}) == 0))
        with self.assertRaises(ValueError):
            sound.music_track({'enabled': 'false'}, 4800, np.ones(4800), ROOT, {})

    def test_silence_does_not_trigger_ducking(self):
        envelope, speech = sound.duck_envelope(np.zeros((48000, 2)))
        self.assertTrue(np.allclose(envelope, 1))
        self.assertFalse(speech.any())

    def test_ducking_has_lookahead_and_recovers_after_speech(self):
        voice = np.zeros((3 * 48000, 2))
        voice[48000:96000] = .08
        envelope, speech = sound.duck_envelope(voice)
        self.assertTrue(speech[60000])
        self.assertLess(envelope[48000 - 960], .8)
        self.assertAlmostEqual(envelope[60000], .35, places=3)
        self.assertGreater(envelope[-1], .97)

    def test_press_cues_use_the_actual_local_motion_clock(self):
        data = json.loads((ROOT / 'episodes/002/m1-sound-cues.json').read_text())
        cues = sound.resolve_cues(data, [0, 5.5, 10.68, 16.72, 22.38, 28.98, 36.75])
        landing = next(c for c in cues if c['asset'] == 'ledger-land.wav')
        self.assertAlmostEqual(landing['at_seconds'], 16.72 + .58 * (22.38 - 16.72))
        self.assertEqual(len(cues), 5)
        self.assertNotIn('paper-turn.wav', [c['asset'] for c in cues])
        single = sound.resolve_cues({'effects': [{'shot': 0, 'gain_db': -20, 'offset_seconds': .2}]}, [0, 3])
        self.assertAlmostEqual(single[0]['at_seconds'], .2)

    def test_invalid_cues_and_changed_assets_are_rejected(self):
        for cue in ({'shot': -1, 'gain_db': -20}, {'shot': 1, 'gain_db': float('nan')},
                    {'shot': 5, 'gain_db': -20, 'offset_seconds': 100}):
            with self.assertRaises(ValueError):
                sound.resolve_cues({'effects': [cue]}, [0, 1, 2, 3, 4, 5, 6])
        with self.assertRaises(ValueError):
            sound.verified_asset(ROOT / 'public/ourbites-audio', '../private.wav', {'assets': {}})
        with self.assertRaises(ValueError):
            sound.verified_asset(ROOT / 'public/ourbites-audio', 'curious-bed.wav',
                                 {'assets': {'curious-bed.wav': 'wrong hash'}})

    def test_every_registered_nonvoice_asset_matches_its_hash(self):
        folder = ROOT / 'public/ourbites-audio'
        provenance = json.loads((folder / 'provenance.json').read_text())
        self.assertEqual(provenance['external_samples'], [])
        for name in provenance['assets']:
            audio = sound.verified_asset(folder, name, provenance)
            self.assertEqual(audio.shape[1], 2)
            self.assertLessEqual(np.max(np.abs(audio)), .71)


if __name__ == '__main__':
    unittest.main()
