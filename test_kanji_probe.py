"""Synthetic controls plus consistency of the published page counts."""

import json
import unittest
from pathlib import Path

from kanji_probe import KMNIST, HAN, MODES, clean, evaluate, features, records, run


class TextProbeTests(unittest.TestCase):
    def test_inventory(self):
        self.assertEqual(len(KMNIST), 10)
        self.assertFalse(any(HAN.fullmatch(c) for c in KMNIST))
        self.assertEqual(clean("カ\u3099<visual_element>画像</visual_element>"), "ガ")

    def test_distinct_quantifiers_become_identical(self):
        # Synthetic sentences, deliberately differing only in the modifier.
        for mode in MODES:
            a = features("共通の", "を使う", mode)
            b = features("個別の", "を使う", mode)
            self.assertEqual(a == b, mode in ("frequency", "kmnist", "kana"))
        self.assertEqual(features("共通の", "を使う", "kmnist"),
                         {(1, "^", "を"), (1, 1, "を")})

    def test_mask_and_side(self):
        s = ["左の単数群と右"]  # One run of length three.
        self.assertEqual(list(records(s, "whole_run")), [(2, "単数群", "左の", "と右")])
        self.assertEqual(list(records(s, "last_character")), [(2, "群", "左の単数", "と右")])
        self.assertNotEqual(features("を", "", "kmnist"), features("", "を", "kmnist"))
        self.assertFalse(features("を" + "空"*12, "", "kmnist"))

    def test_page_exclusion(self):
        # Repeats confined to a single page must not become training examples.
        report = run(["共通の写像に共通", "個別の写像"])
        for mode in MODES:
            r = report["whole_run"]["modes"][mode]
            self.assertEqual(r["eligible"], 2)
            self.assertEqual(r["top5"], 2)
        self.assertEqual(report["whole_run"]["all_positions"], 5)

    def test_nearest_example(self):
        rows = [(2, "個別", "異なる", "から"), (3, "共通", "同じ", "です"),
                (3, "共通", "同じ", "です"), (3, "個別", "異なる", "から")]
        self.assertEqual(evaluate(rows, "japanese")[2], [1, 1, 1])
        self.assertEqual(evaluate(rows, "frequency")[2], [1, 0, 1])

    def test_focus_ranks_and_degenerate_pages(self):
        r = run(["両立的"] + [""]*8 + ["両立的"])
        for m in MODES:
            self.assertEqual(r["whole_run"]["modes"][m]["p11_compatibility_ranks"], [1])
        self.assertEqual(run(["", ""])["whole_run"]["all_positions"], 0)
        with self.assertRaises(ValueError):
            run("共通")

    def test_saved_totals(self):
        saved = Path(__file__).with_name("kanji_scores.json")
        r = json.loads(saved.read_text(encoding="utf-8"))
        self.assertEqual(r["kanji_in_kmnist"], 0)
        for task in ("whole_run", "last_character"):
            denominators = set()
            for name in MODES:
                m = r[task]["modes"][name]
                counts = m["by_page_n_top1_top5"]
                self.assertEqual(set(map(int, counts)), set(range(2, 20)))
                self.assertTrue(all(0 <= a <= b <= n for n, a, b in counts.values()))
                self.assertEqual(tuple(map(sum, zip(*counts.values()))),
                                 (m["eligible"], m["top1"], m["top5"]))
                denominators.add(m["eligible"])
            self.assertEqual(len(denominators), 1)


if __name__ == "__main__":
    unittest.main()
