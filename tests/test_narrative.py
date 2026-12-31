import unittest

from scripts.narrative import narrative_review
from scripts.prepare_copy import ROOT, compile_read, load, reading_page


def example(form="short"):
    return load(ROOT / f"examples/narrative-{form}.json")


class NarrativeTests(unittest.TestCase):
    def test_existing_copy_and_opt_in(self):
        old = load(ROOT / "examples/copy-coffee.json")
        self.assertEqual(narrative_review(old), {})
        with self.assertRaisesRegex(ValueError, "writing.narrative"):
            compile_read(old, require_narrative=True)
        old["scenes"][0]["beats"] = []
        with self.assertRaisesRegex(ValueError, "writing.narrative"):
            compile_read(old)

    def test_direction_is_separate_from_delivery(self):
        ep = example()
        ep["scenes"][0]["beats"][0]["function"] = "<custom cold open>"
        lines, md = compile_read(ep, require_narrative=True)
        self.assertIn("seat → sale → net", md)
        self.assertIn("net → End", md)
        page = reading_page(ep, lines, False)
        self.assertEqual(page.count("<details>"), 2)
        self.assertIn("&lt;custom cold open&gt;", page)
        self.assertNotIn("<custom cold open>", page)
        del ep["writing"]["narrative"]
        for scene in ep["scenes"]:
            del scene["beats"]
        self.assertEqual(compile_read(ep)[0], lines)

    def test_rewrites_and_cuts_require_new_handoffs(self):
        for field, value, reason in [
            ("cue", "buy", "cue"), ("id", "sale", "repeated beat"),
            ("next", "net", "bridge"), ("learn", " ", "learn"),
            ("captions", "", "captions"), ("evidence", None, "evidence")
        ]:
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, reason):
                ep = example()
                ep["scenes"][0]["beats"][0][field] = value
                compile_read(ep)
        ep = example()
        ep["scenes"][1]["beats"].reverse()
        with self.assertRaisesRegex(ValueError, "spoken order"):
            narrative_review(ep)
        ep = example()
        ep["scenes"][0]["narration"] += " Would you give away another one?"
        with self.assertRaisesRegex(ValueError, "cue"):
            narrative_review(ep)
        del ep["scenes"][0]["beats"]
        with self.assertRaisesRegex(ValueError, "door"):
            compile_read(ep)

    def test_long_form_resolves_distinct_questions(self):
        ep = example("long")
        _, md = compile_read(ep, require_narrative=True)
        self.assertIn("**Next question** · What came due", md)
        self.assertIn("**Resolve central question** · How could", md)
        arcs = ep["writing"]["narrative"]["arcs"]
        arcs[1]["question"] = arcs[0]["question"]
        with self.assertRaisesRegex(ValueError, "repeated arc"):
            compile_read(ep)
        arcs.pop(1)
        with self.assertRaisesRegex(ValueError, "unknown arc"):
            compile_read(ep)
        arcs.pop()
        with self.assertRaisesRegex(ValueError, "at least two"):
            compile_read(ep)

    def test_long_form_cannot_drop_or_invert_an_arc_silently(self):
        ep = example("long")
        ep["writing"]["narrative"]["arcs"].reverse()
        with self.assertRaisesRegex(ValueError, "first appearance"):
            compile_read(ep)
        ep = example("long")
        for scene in ep["scenes"]:
            for beat in scene["beats"]:
                if beat["arc"] == "timing":
                    beat["arc"] = "margin"
        with self.assertRaisesRegex(ValueError, "every arc"):
            compile_read(ep)
