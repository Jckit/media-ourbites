import unittest

from scripts.visual_mix import TARGET, measure_mix



class VisualMixTests(unittest.TestCase):
    def test_documentary_layers_count_overlaps_once_and_reject_nonphotographic_props(self):
        shots = [dict(id='scene', start=0, lead='photo')]
        layers = [dict(asset='a', style='photorealistic', purpose='Example', role='example', ranges=[[1, 16]]),
                  dict(asset='b', style='photorealistic', purpose='Clock', role='prop', ranges=[[9, 22]])]
        def measure(items):
            return measure_mix(shots, 30, 30, generated_layers=items, generated_assets={'a','b'})
        report = measure(layers)
        self.assertEqual(report['declaredGeneratedPresence']['frames'], 21)
        self.assertEqual(report['percent']['photo'], 100)
        for change in (dict(style='cartoon'), dict(role='evidence'), dict(ranges=[[1, 31]]),
                       dict(asset='missing'), dict(purpose=''), dict(ranges=[])):
            with self.assertRaises(ValueError):
                measure([dict(layers[0], **change), layers[1]])

    def test_actual_frame_count_not_shot_count(self):
        plan = [dict(id="queue", start=0, lead="footage", source="walk", sourceSeconds=0),
                dict(id="balance", start=24, lead="graphic")]
        data = measure_mix(plan, 30, 30)
        self.assertEqual(data["percent"]["footage"], 80)
        self.assertEqual(sum(r["frames"] for r in data["shots"]), 30)
        self.assertEqual(data["target"], TARGET)

    def test_no_padding_and_no_double_count(self):
        still = dict(start=0, id='a', lead='photo')
        report = measure_mix([still], 60, 30)
        self.assertEqual(report['percent']['photo'], 100)
        self.assertEqual(report['seconds']['footage'], 0)
        for bad in [[], [dict(still, start=1)], [dict(still, lead='footage')],
                    [still, dict(still, start=3)], [still, dict(still, id='b')],
                    [still, dict(still, id='c', start=60)], [dict(still, lead='other')]]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                measure_mix(bad, 60, 30)
