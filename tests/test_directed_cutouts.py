import hashlib
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from scripts.verify_cutouts import verify_cutouts


class CutoutPreflight(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.file = self.root / 'portrait.png'
        Image.new('RGB', (100, 120), 'red').save(self.file)
        self.art = dict(
            file=self.file.name, source='Local photographer', sourceKind='original',
            sha256=hashlib.sha256(self.file.read_bytes()).hexdigest(),
            direction='Preserve the profile and crop below the collar.',
            path='M10 10 H70 V100 H10 Z', native=[100, 120],
            crop=[10, 10, 60, 90], maxWidth=60, grade=[1, 1, 1], rim=2,
        )

    def verify(self, **overrides):
        verify_cutouts({'buyer': {**self.art, **overrides}}, self.root)

    def test_native_size_is_allowed(self):
        self.verify()

    def test_unavailable_or_changed_original(self):
        with self.assertRaisesRegex(ValueError, 'missing local file'):
            self.verify(file='missing.png')
        Image.new('RGB', (100, 120), 'blue').save(self.file)
        with self.assertRaisesRegex(ValueError, 'Source changed'):
            self.verify()

    def test_reference_is_not_a_portrait_source(self):
        for override in [dict(file='codex-clipboard-abc.png'), dict(sourceKind='screenshot'),
                         dict(source=''), dict(direction=' '), dict(path='')]:
            with self.subTest(override=override), self.assertRaisesRegex(ValueError, 'identified original'):
                self.verify(**override)

    def test_check_visible_crop_at_delivery_size(self):
        for override in [dict(crop=[-1, 0, 60, 90]), dict(crop=[41, 10, 60, 90]),
                         dict(native=[120, 100]), dict(maxWidth=61), dict(maxWidth=0)]:
            with self.subTest(override=override), self.assertRaises(ValueError):
                self.verify(**override)

    def test_invalid_visual_treatment(self):
        for override in [dict(grade=[1, 1]), dict(grade=[1, float('nan'), 1]), dict(rim=-1)]:
            with self.subTest(override=override), self.assertRaisesRegex(ValueError, 'grade and rim'):
                self.verify(**override)

    def test_private_asset_must_stay_inside_root(self):
        with self.assertRaisesRegex(ValueError, 'relative asset path'):
            self.verify(file='../portrait.png')


if __name__ == '__main__':
    unittest.main()
