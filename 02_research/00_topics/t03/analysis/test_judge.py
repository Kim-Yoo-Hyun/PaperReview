"""Tests for judge.py on synthetic results only (no main-run data).

Run: python3 test_judge.py   (stdlib unittest)
"""
import csv
import json
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

import judge

UPDATES = judge.CURVE_UPDATES


def write_eval(root: Path, name: str, succ_per_task, exit_code=0, date="20261208",
               criterion=judge.CRITERION, drop=0, dup=False):
    """succ_per_task: 10 ints, successes out of 50 for each task."""
    d = root / f"{date}-{name}"
    d.mkdir(parents=True)
    (d / "run_meta.json").write_text(json.dumps({"exit_code": exit_code}))
    rows = []
    for t, s in enumerate(succ_per_task):
        for k in range(50):
            rows.append([t, k, int(k < s), criterion, "" if k < s else "unclassified"])
    rows = rows[drop:]
    if dup:
        rows.append(rows[0])
    with open(d / "episodes.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["task_id", "trial_id", "success", "success_criterion", "failure_code"])
        w.writerows(rows)


def write_seed(root, s, final, mid=None):
    """final: per-task successes for u50 and u60; mid: for u10-u40 (default = final)."""
    for u in UPDATES:
        write_eval(root, f"s{s}-u{u}", final if u in (50, 60) else (mid or final))


class Judge(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def baseline(self, per_task):
        write_eval(self.root, "sft-a", per_task)
        write_eval(self.root, "sft-b", per_task)

    def test_all_hold(self):
        self.baseline([30] * 10)                  # 0.60 per task
        write_seed(self.root, 0, [34] * 10)       # 0.68, gain 0.08
        write_seed(self.root, 1, [34] * 10)
        write_seed(self.root, 2, [10] + [36] * 9)  # task 0: 0.20 < 0.30 -> collapse
        r = judge.judge(self.root)
        self.assertTrue(r["P1"])
        self.assertEqual(r["P1_seeds_pass"], 3)
        self.assertTrue(r["P2"])
        self.assertEqual(r["seeds"][2]["p2"]["collapsed"], [0])
        self.assertEqual([(s, t) for s, t, _ in r["P3"]["collapsed_pairs"]], [(2, 0)])
        self.assertEqual(r["P3"]["in_band"], 0)    # baseline 0.6 is not in the band

    def test_p1_boundary_is_inclusive(self):
        self.baseline([25] * 10)                   # 0.50
        write_seed(self.root, 0, [28] * 9 + [27])  # 277/500 = 0.554 -> gain 0.054
        write_seed(self.root, 1, [27] * 5 + [28] * 5)  # 275/500 = 0.55 -> gain exactly 0.05
        write_seed(self.root, 2, [27] * 6 + [28] * 4)  # 274/500 = 0.548 -> gain 0.048
        r = judge.judge(self.root)
        gains = {s: r["seeds"][s]["p1"]["gain"] for s in judge.SEEDS}
        self.assertEqual(gains[1], Fraction(5, 100))
        self.assertTrue(r["seeds"][1]["p1"]["pass"])
        self.assertFalse(r["seeds"][2]["p1"]["pass"])
        self.assertTrue(r["P1"])                   # seeds 0 and 1

    def test_p1_fails(self):
        self.baseline([25] * 10)
        write_seed(self.root, 0, [28] * 10)        # pass
        write_seed(self.root, 1, [25] * 10)        # gain 0
        write_seed(self.root, 2, [24] * 10)        # negative
        self.assertFalse(judge.judge(self.root)["P1"])

    def test_p2_strictly_below_half(self):
        self.baseline([25] + [30] * 9)             # task 0: 50/100 -> threshold 25/100
        write_seed(self.root, 0, [13] + [30] * 9)  # u50+u60: 26/100 -> no
        write_seed(self.root, 1, [12] + [30] * 9)  # 24/100 -> collapse
        write_seed(self.root, 2, [30] * 10)
        r = judge.judge(self.root)
        self.assertEqual(r["seeds"][0]["p2"]["collapsed"], [])
        self.assertEqual(r["seeds"][1]["p2"]["collapsed"], [0])
        self.assertTrue(r["P2"])

    def test_p2_exactly_half_is_not_collapse(self):
        self.baseline([20] + [30] * 9)             # task 0: 40/100 -> threshold 20/100
        for s in judge.SEEDS:
            write_seed(self.root, s, [10] + [30] * 9)  # 20/100 exactly half
        self.assertFalse(judge.judge(self.root)["P2"])

    def test_zero_baseline_task_cannot_collapse(self):
        self.baseline([0] + [30] * 9)
        for s in judge.SEEDS:
            write_seed(self.root, s, [0] + [30] * 9)
        r = judge.judge(self.root)
        self.assertFalse(r["P2"])
        self.assertIn(0, r["P3"]["tasks_in_band_at_baseline"])

    def test_p3_band_counts_extremes(self):
        self.baseline([46, 10] + [30] * 8)         # task 0: 0.92, task 1: 0.20
        write_seed(self.root, 0, [20, 4] + [30] * 8)  # both collapse
        write_seed(self.root, 1, [30] * 10)            # task 0: 0.60 >= 0.46 -> no
        write_seed(self.root, 2, [46, 10] + [30] * 8)
        r = judge.judge(self.root)
        self.assertEqual(r["seeds"][0]["p2"]["collapsed"], [0, 1])
        self.assertEqual(r["P3"]["in_band"], 2)
        self.assertEqual(r["P3"]["tasks_in_band_at_baseline"], [0, 1])

    def test_missing_seed_decides_only_when_invariant(self):
        self.baseline([25] * 10)
        write_seed(self.root, 0, [28] * 10)
        write_seed(self.root, 1, [28] * 10)        # seed 2 missing entirely
        r = judge.judge(self.root)
        self.assertTrue(r["P1"])                   # 2 passes already
        self.assertIsNone(r["P2"])                 # no collapse yet, seed 2 unknown
        self.assertEqual(r["P1_seeds_missing"], 1)

    def test_missing_seed_p1_undecided(self):
        self.baseline([25] * 10)
        write_seed(self.root, 0, [28] * 10)
        write_seed(self.root, 1, [25] * 10)
        r = judge.judge(self.root)
        self.assertIsNone(r["P1"])

    def test_missing_seed_with_collapse_decides_p2(self):
        self.baseline([25] * 10)
        write_seed(self.root, 0, [2] + [28] * 9)
        self.assertTrue(judge.judge(self.root)["P2"])

    def test_invalid_runs_are_not_counted(self):
        self.baseline([25] * 10)
        write_seed(self.root, 0, [28] * 10)
        for u in UPDATES:                           # seed 1: u60 failed run
            write_eval(self.root, f"s1-u{u}", [28] * 10, exit_code=255 if u == 60 else 0)
        for u in UPDATES:                           # seed 2: u60 has a missing episode
            write_eval(self.root, f"s2-u{u}", [28] * 10, drop=1 if u == 60 else 0)
        r = judge.judge(self.root)
        self.assertIsNone(r["seeds"][1]["p1"])
        self.assertIsNone(r["seeds"][2]["p1"])
        self.assertIsNone(r["P1"])
        self.assertTrue(any("exit_code 255" in e for e in r["errors"]))
        self.assertTrue(any("누락" in e for e in r["errors"]))

    def test_input_checks(self):
        write_eval(self.root, "dup", [25] * 10, dup=True)
        write_eval(self.root, "crit", [25] * 10, criterion="other")
        write_eval(self.root, "twice", [25] * 10, date="20261208")
        write_eval(self.root, "twice", [25] * 10, date="20261209")
        for name, msg in (("dup", "중복"), ("crit", "성공 기준"), ("twice", "여러 개"), ("none", "없음")):
            with self.assertRaises(judge.InputError) as cm:
                judge.load_eval(self.root, name)
            self.assertIn(msg, str(cm.exception))

    def test_failed_run_then_rerun_uses_the_rerun(self):
        self.baseline([25] * 10)
        write_eval(self.root, "s0-u60", [0] * 10, exit_code=255, date="20261207")
        write_eval(self.root, "s0-u60", [30] * 10, date="20261209")
        self.assertEqual(judge.find_run(self.root, "s0-u60").name, "20261209-s0-u60")
        self.assertEqual(judge.load_eval(self.root, "s0-u60")[0], (30, 50))
        write_eval(self.root, "s1-u60", [0] * 10, exit_code=255, date="20261207")
        write_eval(self.root, "s1-u60", [0] * 10, exit_code=134, date="20261209")
        with self.assertRaises(judge.InputError) as cm:   # both failed: the later one is reported
            judge.load_eval(self.root, "s1-u60")
        self.assertIn("exit_code 134", str(cm.exception))

    def test_no_baseline_no_judgement(self):
        write_seed(self.root, 0, [28] * 10)
        r = judge.judge(self.root)
        self.assertFalse(r["decided"])

    def test_name_match_is_exact(self):
        self.baseline([25] * 10)
        write_eval(self.root, "s0-u60x", [50] * 10)  # must not be taken for s0-u60
        with self.assertRaises(judge.InputError):
            judge.load_eval(self.root, "s0-u60")

    def test_normalized_gain_is_auxiliary(self):
        self.baseline([46] * 9 + [50])              # tasks 0-8: 0.92, task 9: 1.00
        write_seed(self.root, 0, [48] * 9 + [50])   # u60 agg 482/500
        write_seed(self.root, 1, [23] + [46] * 8 + [50])
        r = judge.judge(self.root)
        base = Fraction(464, 500)
        self.assertEqual(r["seeds"][0]["p1"]["ng"], (Fraction(482, 500) - base) / (1 - base))
        self.assertEqual(r["seeds"][0]["p2"]["tasks"][0]["ng"], Fraction(1, 2))     # 0.96 vs 0.92
        self.assertEqual(r["seeds"][1]["p2"]["tasks"][0]["ng"], Fraction(-23, 4))   # 0.46 vs 0.92
        self.assertIsNone(r["seeds"][0]["p2"]["tasks"][9]["ng"])                    # no headroom
        # verdicts come only from the pre-registered numbers
        self.assertFalse(r["seeds"][0]["p1"]["pass"])                               # gain 0.036 < 0.05
        self.assertEqual(r["seeds"][1]["p2"]["collapsed"], [])                      # 0.46 is exactly half
        md = judge.render(r)
        self.assertIn("## 보조 지표: normalized gain (판정 아님)", md)
        self.assertIn("| 시드 0 | +0.50 | +0.50 |", md)
        self.assertIn("| 시드 2 | 누락 |", md)
        self.assertIn("천장 단서", md)
        json.dumps(judge.to_json(r), ensure_ascii=False)

    def test_band_chance(self):
        q = Fraction(7, 10)
        self.assertAlmostEqual(judge.band_chance(1, q), 0.7)
        self.assertAlmostEqual(judge.band_chance(2, q), 0.49)
        self.assertAlmostEqual(judge.band_chance(4, q), 4 * 0.7 ** 3 * 0.3 + 0.7 ** 4)  # 3/4 > 0.7
        self.assertAlmostEqual(judge.band_chance(10, q), sum(       # 7/10 is not > 0.7
            __import__("math").comb(10, j) * 0.7 ** j * 0.3 ** (10 - j) for j in (8, 9, 10)))

    def test_render_and_json(self):
        self.baseline([30] * 10)
        write_seed(self.root, 0, [34] * 10)
        r = judge.judge(self.root)
        md = judge.render(r)
        self.assertIn("## P1", md)
        self.assertIn("미정(입력 누락)", md)
        json.dumps(judge.to_json(r), ensure_ascii=False)


if __name__ == "__main__":
    unittest.main(verbosity=1)
