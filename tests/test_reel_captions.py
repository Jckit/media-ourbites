"""Reel editing works without any private clock, typeface or audio files."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts.build_captions import build, check_director_beats, directed_groups, phrase_units, word_reveals


class ReelTests(unittest.TestCase):
    def setUp(self):
        self.words = [dict(text=text, startSourceSeconds=i*.25, endSourceSeconds=i*.25+.20,
                           lineId="coffee", semantic="emphasis" if i == 2 else "normal")
                      for i, text in enumerate("Coffee sales rose by 25 percent.".split())]
        self.style = {"maxCharacters": 24, "holdMs": 220}
        self.edit = {"rows": [[0, 3]], "accents": [
            {"at": 2, "quote": "rose", "look": "rise", "scale": 1.15}]}

    def test_phrase_and_word_srt_keep_the_number_on_its_beat(self):
        groups = directed_groups(self.words, self.edit, self.style)
        self.assertEqual(groups[0]["text"], "Coffee sales rose\nby 25 percent.")
        cues = list(word_reveals(groups, self.words))
        self.assertNotIn("25", cues[3][2])
        self.assertEqual(cues[4], (1000, 1250, "Coffee sales rose\nby 25"))

    def test_names_and_amounts_keep_each_spoken_onset(self):
        text = "When Maya Li bought Blue Bean for $3 million.".split()
        words = [dict(text=t, lineId="read", startSourceSeconds=i/5, endSourceSeconds=(i+1)/5)
                 for i,t in enumerate(text)]
        units = phrase_units(words)
        self.assertEqual([u['quote'] for u in units], ["Maya Li", "Blue Bean", "$3 million."])
        edit = dict(rows=[[0], [3], [6]], units=units,
                    accents=[dict(**u, look="green", scale=1.1) for u in units])
        groups = directed_groups(words, edit, self.style)
        cues = list(word_reveals(groups, words))
        self.assertEqual(cues[1][2], "When Maya")
        self.assertEqual(cues[7][2], "for $3")
        self.assertEqual(cues[8][2], "for $3 million.")
        for at, quote in [(2, "Li"), (4, "Blue"), (7, "$3"), (8, "million.")]:
            with self.assertRaisesRegex(ValueError, "complete caption unit"):
                directed_groups(words, edit | dict(accents=[dict(at=at, quote=quote,
                                look="green", scale=1.1)]), self.style)
        with self.assertRaisesRegex(ValueError, "one row"):
            directed_groups(words, edit | dict(rows=[[0,2],[3],[6]]), self.style)
        with self.assertRaisesRegex(ValueError, "Stale caption unit"):
            directed_groups(words, edit | dict(units=[dict(at=1,quote="Maya Kim")]), self.style)

    def test_name_detection_stops_at_breaks(self):
        words = [w | {"text": t} for w,t in zip(self.words, ["Start.", "Maya", "Li", "Lee"])]
        words[3]["lineId"] = "next"
        self.assertEqual(phrase_units(words), [dict(at=1, quote="Maya Li")])

    def test_bad_edits_fail_closed(self):
        for rows in [[[1]], [[0, 2, 3]], [[0, 0]], [[0]]]:
            with self.assertRaises(ValueError):
                directed_groups(self.words, self.edit | {"rows": rows}, self.style)
        for override in [{"at": 4}, {"look": "blue"}, {"scale": 2}, {"quote": "rose by"}]:
            with self.assertRaises(ValueError):
                directed_groups(self.words, self.edit | {"accents": [self.edit["accents"][0] | override]}, self.style)

    def test_director_can_leave_the_picture_in_charge(self):
        plan = {"rows": [[0], [3]], "accents": [], "beats": [
            dict(shot="sales", picture="Bar extends to the spoken value", groups=[0,3],
                 why="Read the graph without a competing flash", choice="plain")]}
        groups = directed_groups(self.words, plan, self.style)
        check_director_beats(plan, groups)
        for override in [dict(groups=[3]), dict(groups=[0]), dict(groups=[0,0]),
                         dict(why=" "), dict(picture=""), dict(shot=None), dict(choice="accent")]:
            with self.assertRaises(ValueError):
                check_director_beats(plan | {"beats": [plan["beats"][0] | override]}, groups)
        with self.assertRaisesRegex(ValueError, "conflicts"):
            check_director_beats(plan | {"accents": self.edit["accents"]}, groups)

    def test_rebuild_keeps_authored_direction(self):
        import hashlib
        from PIL import ImageFont
        font = ImageFont.load_default()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / "public/ourbites-fonts"
            folder.mkdir(parents=True)
            (folder / "test.ttf").write_bytes(b"fixture")
            tpl = root / "template.json"
            tpl.write_text(json.dumps(self.style | dict(fontSize=96, fontFile="test.ttf",
                fontSha256=hashlib.sha256(b"fixture").hexdigest(), maxWidth=864, maxPhraseMs=1800,
                gapMs=350, strokeWidth=5)))
            out = root / "captions.json"
            file = root / "caption-direction.json"
            with patch("scripts.build_captions.ROOT", root), patch.object(ImageFont, "truetype", return_value=font):
                build({"words": self.words}, out, root/"preview.srt", tpl)
                draft = json.loads(file.read_text())
                self.assertEqual(draft["suggestions"], [{"at": 2, "quote": "rose"}])
                self.assertEqual(draft["accents"], [])
                self.assertEqual(json.loads(out.read_text())[0]["direction"]["accents"], [])
                with self.assertRaisesRegex(ValueError, "Creative Director"):
                    build({"words": self.words}, out, root/"preview.srt", tpl, require_direction=True)
                alt = root / "sample"
                alt.mkdir()
                sample = [w | {"text": t, "semantic": "emphasis" if i in (1, 3) else "normal"}
                          for i, (w,t) in enumerate(zip(self.words, "Maya Li earned $2 million.".split()))]
                build({"words": sample}, alt/"captions.json", alt/"preview.srt", tpl)
                plan = json.loads((alt/"caption-direction.json").read_text())
                self.assertEqual([a["quote"] for a in plan["suggestions"]], ["Maya Li", "$2 million."])
                self.assertEqual(plan["accents"], [])
                self.assertTrue({1,4}.isdisjoint(x for row in plan["rows"] for x in row))
                file.write_text(json.dumps(self.edit))
                build({"words": self.words}, out, root/"preview.srt", tpl)
                self.assertEqual(json.loads(out.read_text())[0]["direction"], self.edit)
                self.assertEqual(json.loads(file.read_text()), self.edit)
                authored = self.edit | {"beats": [dict(shot="turn", groups=[0], picture="Still storefront",
                                                        choice="accent", why="Movement in the verb carries the change")]}
                file.write_text(json.dumps(authored))
                build({"words": self.words}, out, root/"preview.srt", tpl, require_direction=True)
                self.assertEqual(json.loads(file.read_text()), authored)
                self.assertEqual(json.loads(out.read_text())[0]["direction"], self.edit)
