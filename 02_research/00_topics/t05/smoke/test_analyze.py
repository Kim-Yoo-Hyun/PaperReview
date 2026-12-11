"""Checks for analyze.py on synthetic episodes (numpy only). Run in the image: python -m unittest test_analyze -v"""

import unittest

import numpy as np

from analyze import k_hat, verdict, wilson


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


if __name__ == "__main__":
    unittest.main()
