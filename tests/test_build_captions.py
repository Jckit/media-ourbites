import json
from pathlib import Path
import unittest

from scripts.build_captions import layout, stamp, word_reveals, TEMPLATE


class TestFont:
    def getbbox(self, text, stroke_width):
        return 0, 0, sum(20 if c == 'W' else 5 for c in text) + stroke_width*2, 20


def token(text, start, line='1'):
    return dict(text=text, startSourceSeconds=start, endSourceSeconds=start+.25, lineId=line)


class CaptionTests(unittest.TestCase):
    def setUp(self):
        self.style = json.loads(TEMPLATE.read_text())

    def test_pixel_and_character_limits_are_independent(self):
        words = [token('WWW', 0), token('WWW', .3)]
        for limits in [dict(maxWidth=100), dict(maxCharacters=6)]:
            pages = layout(words, self.style | limits, TestFont())
            self.assertEqual([p['text'] for p in pages], ['WWW', 'WWW'])

    def test_pause_or_authored_boundary_breaks_a_page(self):
        for second in [token('now', 1), token('now', .3, '2')]:
            pages = layout([token('why', 0), second], self.style, TestFont())
            self.assertEqual(len(pages), 2)
            self.assertLessEqual(pages[0]['endMs'], pages[1]['startMs'])
            self.assertLessEqual(pages[0]['endMs'], 470)

    def test_long_amount_joins_short_lead_but_digits_wait(self):
        words = [token('He', 0), token('paid', .14), token('$114.75.', .31)]
        words[-1]['endSourceSeconds'] = 2.45
        pages = layout(words, self.style, TestFont())
        self.assertEqual([p['text'] for p in pages], ['He paid $114.75.'])
        self.assertEqual(list(word_reveals(pages, words))[1], (140, 310, 'He paid'))

    def test_fail_instead_of_splitting_an_amount_or_fabricating_timing(self):
        for words in [[], [token('$114.75', 0)], [token('a', .3), token('b', .3)]]:
            with self.assertRaises(ValueError):
                layout(words, self.style | dict(maxCharacters=5), TestFont())

    def test_template_preserves_irregular_word_clock(self):
        words = [token("Price", 0), token("rose", .46), token("by", .81), token("5%", 1.16)]
        pages = layout(words, self.style, TestFont())
        steps = list(word_reveals(pages, words))
        self.assertEqual(len(steps), len(words))
        for (start, end, text), word in zip(steps, words):
            self.assertEqual(start, round(word['startSourceSeconds'] * 1000))
            self.assertGreater(end, start)
            self.assertEqual(text.split()[-1], word['text'])
        self.assertTrue(all(b[0] >= a[1] for a, b in zip(steps, steps[1:])))
        self.assertEqual(stamp(3600444), '01:00:00,444')
