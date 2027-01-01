import json
from pathlib import Path
import tempfile
import unittest
import wave

from scripts.prepare_copy import (ROOT, check_durations, compile_read, join_sections,
                                  load, match_takes, reading_page, stress_match)


class SpokenCopyTests(unittest.TestCase):
    def setUp(self):
        self.offer = load(ROOT / "examples/copy-coffee.json")

    def test_opening_options_are_silent_and_bound_to_copy(self):
        before, _ = compile_read(self.offer)
        proof = self.offer["writing"]["references"][0]
        choices = self.offer["writing"]["openings"] = [
            dict(line=before[0]["text"], picture="Shop sign", reason="Recognizable", source=proof),
            dict(line="What did Max spend?", picture="<shop>", reason="Slower", source=proof),
        ]
        lines, md = compile_read(self.offer)
        self.assertEqual(lines, before)
        self.assertIn("In the cut", md)
        self.assertIn("What did Max spend?", md)
        page = reading_page(self.offer, lines, False)
        self.assertIn("&lt;shop&gt;", page)
        self.assertNotIn("<shop>", page)
        choices[0]["line"] = "Outdated lead."
        with self.assertRaisesRegex(ValueError, "first spoken"):
            compile_read(self.offer)
        choices[0]["line"] = before[0]["text"]
        choices[1]["source"] = "unsupported"
        with self.assertRaisesRegex(ValueError, "writing.references"):
            compile_read(self.offer)
        choices[1] = choices[0]
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            compile_read(self.offer)

    def test_two_subjects_share_one_format(self):
        alternate = json.loads(json.dumps(self.offer))
        alternate['scenes'] = alternate['scenes'][:1]
        alternate['scenes'][0]['narration'] = 'Imagine your repair shop offers a dollar off every fix. The catch? Five dollars a month.'
        alternate['scenes'][0]['copy']['delivery'][0]['stress'] = 'every fix'
        alternate['scenes'][0]['copy']['delivery'][-1]['pause_ms'] = 0
        for doc in (self.offer, alternate):
            lines, marked = compile_read(doc)
            self.assertEqual(" ".join(l["text"] for l in lines),
                             " ".join(s["narration"] for s in doc["scenes"]))
            page = reading_page(doc, lines, True)
            self.assertEqual(page.count("<b>"), len(lines))
            self.assertIn('src="read.wav"', page)
            self.assertNotIn("<audio", reading_page(doc, lines, False))
            for line in lines:
                self.assertIn("**" + line["stress"] + "**", marked)
                self.assertNotIn("**", line["text"])

    def test_stale_notes_and_unusable_stress(self):
        for stress in ["one", "o", "three"]:
            with self.assertRaises(ValueError):
                stress_match("one or one", stress)
        scene = self.offer["scenes"][0]
        scene["narration"] += " Why?"
        with self.assertRaisesRegex(ValueError, "sentence count"):
            compile_read(self.offer)

    def test_markup_and_missing_evidence(self):
        self.offer["scenes"][0]["narration"] += " [pause]"
        with self.assertRaisesRegex(ValueError, "markup"):
            compile_read(self.offer)
        self.offer["writing"]["references"] = []
        with self.assertRaisesRegex(ValueError, "passage"):
            compile_read(self.offer)

    def test_reject_long_noisy_take(self):
        with self.assertRaisesRegex(ValueError, "Inspect long take"):
            check_durations([{"text": "Zero."}],
                            [{"section": 1, "start_seconds": 1, "end_seconds": 8.58}])

    def test_pauses_are_per_join_and_checked(self):
        with tempfile.TemporaryDirectory() as name:
            folder = Path(name)
            with wave.open(str(folder / "take.wav"), "wb") as w:
                w.setparams((1, 2, 8000, 0, "NONE", ""))
                w.writeframes((1500).to_bytes(2, "little") * 800)
            takes = [folder / "take.wav"] * 3
            times = join_sections(takes, folder / "test.wav", [50, 250])
            self.assertEqual([t["start_seconds"] for t in times], [0, .15, .5])
            for bad in ([50], [0, -1], [True, 20], [3, 1500]):
                with self.assertRaises(ValueError):
                    join_sections(takes, folder / "invalid.wav", bad)

    def test_pickups_must_match_text_and_preset(self):
        with tempfile.TemporaryDirectory() as name:
            folder = Path(name)
            (folder / "generation.json").write_text(json.dumps({"preset": {}, "sections": ["Hi."]}))
            (folder / "001.wav").touch()
            self.assertEqual(match_takes([{"text": "Hi."}], [folder], {}), [folder / "001.wav"])
            with self.assertRaisesRegex(ValueError, "preset changed"):
                match_takes([{"text": "Hi."}], [folder], {"tempo_scale": 1.5})
            with self.assertRaisesRegex(ValueError, "stale"):
                match_takes([{"text": "No."}], [folder], {})
