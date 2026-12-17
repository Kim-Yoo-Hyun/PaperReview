"""Checks for analyze.py on synthetic episodes (numpy only). Run in the image: python -m unittest test_analyze -v"""

import unittest

import numpy as np

from analyze import k_hat, repeat_check, verdict, verdict_b1, verdict_r, wilson


def episodes(success_rate, shift_mm, n_tasks=10, per_task=50, seed=0):
    rng = np.random.default_rng(seed)
    out = []
    for t in range(n_tasks):
        base = 5.0 * t  # task-specific grasp point; cancels against the reference
        for k in range(per_task):
            out.append({"task": f"task{t}", "success": str(int(rng.random() < success_rate)), "closed": "1",
                        "d_u_mm": str(base + shift_mm + rng.normal(0, 2.0))})
    return out


class AnalyzeTest(unittest.TestCase):
    def test_wilson_contains_the_rate(self):
        lo, hi = wilson(45, 50)
        self.assertLess(lo, 0.9)
        self.assertGreater(hi, 0.9)

    def test_k_hat_recovers_the_injected_shift(self):
        r = k_hat(episodes(0.9, 24.0, seed=1), episodes(0.9, 0.0, seed=2), 30.0)
        self.assertAlmostEqual(r["k_hat"], 0.8, delta=0.03)
        self.assertTrue(r["systematic_grasp_offset"])

    def test_tasks_with_few_closes_are_excluded(self):
        test = episodes(0.9, 10.0, n_tasks=2, seed=3)
        for e in test:
            if e["task"] == "task1":
                e["closed"] = "0"
        ref = episodes(0.9, 0.0, n_tasks=3, seed=4)
        for e in ref:
            if e["task"] == "task2":
                e["closed"] = "0"
        r = k_hat(test, ref, 30.0)
        self.assertEqual(r["tasks"], ["task0"])
        self.assertEqual(r["n_excluded"], 2)
        by_task = {x["task"]: x for x in r["excluded"]}
        self.assertEqual(by_task["task1"]["closed_run"], 0)
        self.assertEqual(by_task["task1"]["closed_reference"], 50)
        self.assertTrue(by_task["task1"]["reason"].endswith("in run"))
        self.assertTrue(by_task["task2"]["reason"].endswith("in run and reference"))

    def test_verdicts(self):
        aligned = {("i", s): episodes(0.92, 0.0, seed=10 + s) for s in (0, 1)}
        failing = {("iii", s): episodes(0.60, 20.0, seed=20 + s) for s in (0, 1)}
        same = {("iii", s): episodes(0.92, 1.0, seed=30 + s) for s in (0, 1)}
        self.assertEqual(verdict({**aligned, **failing}, 30.0)["result"], "pass (failure exists)")
        self.assertEqual(verdict({**aligned, **same}, 30.0)["result"], "no premise")
        weak = {("i", s): episodes(0.5, 0.0, seed=40 + s) for s in (0, 1)}
        self.assertTrue(verdict({**weak, **failing}, 30.0)["result"].startswith("prerequisite failed"))
        mixed = {("iii", 0): episodes(0.60, 20.0, seed=50), ("iii", 1): episodes(0.90, 20.0, seed=51)}
        self.assertTrue(verdict({**aligned, **mixed}, 30.0)["result"].startswith("boundary"))


def b1_runs(iv, ii, extra=None):
    """Stage-A-like (i) and (iii) on seeds 0 and 1, plus (ii) and (iv) given as (rate, shift_mm) per seed."""
    runs = {("i", s): episodes(0.94, 0.0, seed=60 + s) for s in (0, 1)}
    runs.update({("iii", s): episodes(0.80, 21.0, seed=62 + s) for s in (0, 1)})
    for s, (rate, shift) in iv.items():
        runs[("iv", s)] = episodes(rate, shift, seed=70 + s)
    for s, (rate, shift) in ii.items():
        runs[("ii", s)] = episodes(rate, shift, seed=80 + s)
    return runs


class StageB1Test(unittest.TestCase):
    def test_relation_supported_and_h4_rejected(self):
        v = verdict_b1(b1_runs({0: (0.94, 0.5), 1: (0.94, 0.5)}, {0: (0.80, 5.0), 1: (0.80, 5.0)}), 30.0)
        self.assertEqual(v["o3"]["final"], "relation supported")
        self.assertEqual(v["o2"]["final"], "H4 rejected")
        self.assertEqual(v["result"], "O3: relation supported; O2: H4 rejected (no repeat evaluation)")

    def test_relation_rejected_and_h4_adds(self):
        v = verdict_b1(b1_runs({0: (0.80, 21.0), 1: (0.80, 21.0)}, {0: (0.55, 5.0), 1: (0.55, 5.0)}), 30.0)
        self.assertEqual(v["o3"]["final"], "relation rejected")
        self.assertEqual(v["o2"]["final"], "H4 adds")

    def test_relation_with_another_loss(self):
        v = verdict_b1(b1_runs({0: (0.70, 0.5), 1: (0.70, 0.5)}, {0: (0.80, 5.0), 1: (0.80, 5.0)}), 30.0)
        self.assertEqual(v["o3"]["final"], "relation, with another loss")

    def test_boundary_then_means(self):
        iv, ii = {0: (0.94, 0.5), 1: (0.94, 9.0)}, {0: (0.80, 5.0), 1: (0.80, 5.0)}
        v = verdict_b1(b1_runs(iv, ii), 30.0)
        self.assertEqual(v["o3"]["final"], "boundary")
        self.assertEqual(v["o2"]["final"], "H4 rejected")
        self.assertTrue(v["result"].startswith("boundary"))
        v3 = verdict_b1(b1_runs({**iv, 2: (0.94, 0.5)}, {**ii, 2: (0.80, 5.0)}), 30.0)  # k̂ mean ≈ 0.11
        self.assertEqual(v3["o3"]["two_seed"], "boundary")
        self.assertEqual(v3["o3"]["final"], "relation supported")
        self.assertEqual(v3["o2"]["final"], "H4 rejected")  # decided on two seeds, kept
        self.assertEqual(v3["means"]["seeds_used"]["i"], [0, 1])
        v4 = verdict_b1(b1_runs({**iv, 2: (0.94, 9.0)}, {**ii, 2: (0.80, 5.0)}), 30.0)  # k̂ mean ≈ 0.21
        self.assertEqual(v4["o3"]["final"], "mixed")

    def test_seed_sets_are_checked(self):
        with self.assertRaises(ValueError):
            verdict_b1(b1_runs({0: (0.94, 0.5)}, {0: (0.80, 5.0), 1: (0.80, 5.0)}), 30.0)
        with self.assertRaises(ValueError):
            verdict_b1(b1_runs({0: (0.94, 0.5), 2: (0.94, 0.5)}, {0: (0.80, 5.0), 2: (0.80, 5.0)}), 30.0)

    def test_repeat_evaluation(self):
        runs = b1_runs({0: (0.94, 0.5), 1: (0.94, 0.5)}, {0: (0.80, 5.0), 1: (0.80, 5.0)})
        for e in runs[("i", 0)]:  # episodes.csv carries task_id and init_state
            e["task_id"], e["init_state"] = e["task"], e["d_u_mm"]
        same = [dict(e) for e in runs[("i", 0)]]
        v = verdict_b1(runs, 30.0, ("i", 0, same))
        self.assertEqual(v["repeat"]["identical_episodes"], len(same))
        self.assertEqual(v["repeat"]["diff"], 0.0)
        self.assertEqual(v["result"], "O3: relation supported; O2: H4 rejected")
        moved = [dict(e) for e in same]
        for e in moved[:40]:  # 40 of 500 successes flipped: -8 pp
            e["success"] = "0" if e["success"] == "1" else "1"
        r = repeat_check(runs[("i", 0)], moved, 30.0)
        self.assertEqual(r["same_success"], len(same) - 40)
        v = verdict_b1(runs, 30.0, ("i", 0, moved))
        self.assertTrue(v["repeat"]["hold"])
        self.assertTrue(v["result"].startswith("on hold"))
        self.assertTrue(verdict_b1(runs, 30.0)["result"].endswith("(no repeat evaluation)"))
        with self.assertRaises(ValueError):
            verdict_b1(runs, 30.0, ("i", 0, same[:-1]))



def r_runs(ivr, extra=None, ir_rate=0.9, with_i=False):
    """ir seeds 0 and 1 at shift 0; ivr at the given per-seed shifts (mm); optional third ivr seed."""
    runs = {("ir", s): episodes(ir_rate, 0.0, seed=40 + s) for s in (0, 1)}
    for s, mm in enumerate(ivr):
        runs[("ivr", s)] = episodes(0.85, mm, seed=50 + s)
    if extra is not None:
        runs[("ivr", 2)] = episodes(0.85, extra, seed=52)
    if with_i:
        runs.update({("i", s): episodes(0.95, -6.0, seed=60 + s) for s in (0, 1)})
    return runs


class StageRTest(unittest.TestCase):
    def test_layout_and_trajectory_readings(self):
        self.assertEqual(verdict_r(r_runs([1.5, 3.0]), 30.0)["o6"]["final"], "(나) supported")
        self.assertEqual(verdict_r(r_runs([18.0, 21.0]), 30.0)["o6"]["final"], "(가) supported")

    def test_boundary_then_mean_or_mixed(self):
        v = verdict_r(r_runs([4.0, 18.0]), 30.0)
        self.assertEqual(v["o6"]["final"], "boundary")
        self.assertIn("add one seed to ivr", v["result"])
        v = verdict_r(r_runs([4.0, 18.0], extra=21.0), 30.0)  # mean k̂ about 0.48
        self.assertEqual(v["o6"]["final"], "mixed")
        v = verdict_r(r_runs([4.0, 18.0], extra=30.0), 30.0)  # mean k̂ about 0.58
        self.assertEqual(v["o6"]["final"], "(가) supported")
        self.assertEqual(v["seeds"]["ivr"], [0, 1, 2])

    def test_prerequisite_and_recorded_quantities(self):
        v = verdict_r(r_runs([18.0, 21.0], ir_rate=0.6), 30.0)
        self.assertFalse(v["prerequisite_met"])
        self.assertIsNone(v["o6"])
        v = verdict_r(r_runs([18.0, 21.0], with_i=True), 30.0)
        self.assertEqual(v["o6"]["final"], "(가) supported")  # (i) runs do not enter the reference
        self.assertAlmostEqual(v["ir_against_i_recorded"]["ir:0"]["k_hat"], 0.2, delta=0.03)
        self.assertIn("rate_ir_minus_ivr_recorded", v["per_seed"][0])

    def test_seed_sets_are_checked(self):
        runs = r_runs([18.0, 21.0])
        del runs[("ivr", 1)]
        with self.assertRaises(ValueError):
            verdict_r(runs, 30.0)
        runs = r_runs([18.0, 21.0])
        runs[("iii", 0)] = runs[("ir", 0)]
        with self.assertRaises(ValueError):
            verdict_r(runs, 30.0)


if __name__ == "__main__":
    unittest.main()
