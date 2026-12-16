"""Tests for judge.py on synthetic results only (no retest run exists yet).

The task table is the real lp/spatial_categories.csv; every success value is made up.
Run: python3 test_judge.py   (stdlib unittest)
"""
import csv
import json
import math
import tempfile
import unittest
from pathlib import Path

import judge

TASKS = judge.load_tasks()
UNITS = judge.units(TASKS)
BASES = list(UNITS["base"])


def ckpt(s, suffix=""):
    return (f"/data/runs/rt-s{s}{suffix}/libero_spatial_grpo_evo1/checkpoints/global_step_60/"
            "actor/model_state_dict/full_weights.pt")


def write_eval(d: Path, succ: dict, criterion=judge.CRITERION, drop=0, **meta):
    d.mkdir(parents=True)
    m = {"exit_code": 0, "mode": "eval", "max_steps": 350, "lp_initstate": 1, "ckpt_path": None,
         "overrides": [], "image_id": "sha256:img"}
    m.update(meta)
    (d / "run_meta.json").write_text(json.dumps(m))
    rows = [[t, 0, TASKS[t][1], succ[t], criterion, "" if succ[t] else "unclassified"] for t in sorted(succ)][drop:]
    with open(d / "episodes.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["task_id", "trial_id", "category", "success", "success_criterion", "failure_code"])
        w.writerows(rows)


def start():
    return {t: int(t % 3 != 0) for t in TASKS}  # about 0.667, every unit has successes


def flip(succ, ts, value):
    out = dict(succ)
    for t in ts:
        out[t] = value
    return out


class Case(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.a_dir, self.res = root / "lp" / "20261216-sp350-init", root / "results"
        self.res.mkdir(parents=True)

    def tearDown(self):
        self.tmp.cleanup()

    def put(self, a, b=None, seeds=None):
        write_eval(self.a_dir, a)
        if b is not None:
            write_eval(self.res / "20261217-sp350-init-b", b)
        for s, x in (seeds or {}).items():
            write_eval(self.res / f"20261220-s{s}-u60", x, ckpt_path=ckpt(s))

    def run_(self, stage="final"):
        r = judge.judge(stage, self.a_dir, self.res)
        judge.render(r)
        json.dumps(judge.to_json(r))
        return r


class Units(unittest.TestCase):
    def test_real_table(self):
        self.assertEqual(len(UNITS["base"]), 10)
        sizes = sorted(map(len, UNITS["base"].values()))
        self.assertEqual((sizes[0], sizes[-1], sum(sizes)), (180, 280, 2402))
        self.assertEqual(len(UNITS["category"]), 7)
        self.assertEqual(len(UNITS["cell"]), 70)
        self.assertEqual(sum(map(len, UNITS["cell"].values())), 2402)

    def test_flags_exact(self):
        self.assertEqual(judge.flags(100, 40, 400), (True, False))   # drop 60 = 3 sqrt(400), below half
        self.assertEqual(judge.flags(100, 41, 400), (False, False))  # drop 59 < 60
        self.assertEqual(judge.flags(100, 60, 100), (False, True))   # drop 40 >= 30, not below half
        self.assertEqual(judge.flags(4, 1, 4), (False, False))       # below half, drop 3 < 6
        self.assertEqual(judge.flags(4, 1, 0), (True, False))        # D = 0 counts as 1: 9 >= 9
        self.assertEqual(judge.flags(0, 0, 0), (False, False))
        self.assertEqual(judge.flags(10, 12, 5), (False, False))     # a rise


class Judge(Case):
    def test_identical_runs(self):
        a = start()
        self.put(a, a, {s: a for s in judge.SEEDS})
        r = self.run_()
        self.assertFalse(r["check"]["stop"])
        self.assertEqual((r["P1"], r["P2"], r["row"]), (False, False, "5"))

    def test_collapse_one_base_task(self):
        a = start()
        b = flip(a, UNITS["base"][BASES[1]][:30], 1)  # some run-to-run discordance
        x = flip(a, UNITS["base"][BASES[0]], 0)
        self.put(a, b, {0: x, 1: a, 2: a})
        r = self.run_()
        self.assertEqual(r["seeds"][0]["collapsed"]["base"], [BASES[0]])
        self.assertEqual(r["seeds"][1]["collapsed"]["base"], [])
        self.assertEqual((r["P1"], r["P2"], r["row"]), (False, True, "4"))

    def test_decline_not_collapse(self):
        a = start()
        ts = [t for t in UNITS["base"][BASES[2]] if a[t]]
        x = flip(a, ts[:len(ts) // 3], 0)  # one third of the successes lost: not below half
        self.put(a, a, {0: x, 1: a, 2: a})
        r = self.run_()
        self.assertEqual(r["seeds"][0]["collapsed"]["base"], [])
        self.assertEqual(r["seeds"][0]["declined"]["base"], [BASES[2]])
        self.assertFalse(r["P2"])

    def test_p1_boundary_and_rows(self):
        a = start()
        fails = [t for t in sorted(TASKS) if not a[t]]
        up121, up120 = flip(a, fails[:121], 1), flip(a, fails[:120], 1)  # 0.05 x 2402 = 120.1
        self.put(a, a, {0: up121, 1: up121, 2: up120})
        r = self.run_()
        self.assertEqual([r["seeds"][s]["p1"] for s in judge.SEEDS], [True, True, False])
        self.assertEqual((r["P1"], r["P2"], r["row"]), (True, False, "3b"))

    def test_p1_all_three(self):
        a = start()
        up = flip(a, [t for t in sorted(TASKS) if not a[t]][:121], 1)
        self.put(a, a, {s: up for s in judge.SEEDS})
        self.assertEqual(self.run_()["row"], "3")

    def test_missing_seeds(self):
        a = start()
        up = flip(a, [t for t in sorted(TASKS) if not a[t]][:121], 1)
        self.put(a, a, {0: up, 1: up})
        r = self.run_()
        self.assertEqual((r["P1"], r["P2"], r["row"]), (True, None, "미정(입력 누락)"))
        self.assertEqual(judge.next_row({**r, "P2": False}), "3 또는 3b(입력 누락)")
        self.tearDown(); self.setUp()
        self.put(a, a, {0: up})
        r = self.run_()
        self.assertIsNone(r["P1"])

    def test_no_b(self):
        a = start()
        self.put(a, None, {s: a for s in judge.SEEDS})
        r = self.run_()
        self.assertIsNone(r["check"])
        self.assertIsNone(r["P2"])
        self.assertEqual(r["P1"], False)

    def test_p3_cells(self):
        a = start()
        cell = next(u for u, ts in UNITS["cell"].items() if len(ts) >= 30)
        x = flip(a, UNITS["cell"][cell], 0)
        self.put(a, a, {0: x, 1: a, 2: a})
        r = self.run_()
        self.assertIn((0, cell), r["P3"]["pairs"])


class Check(Case):
    def test_proceed(self):
        a = start()
        b = flip(a, [t for t in sorted(TASKS) if t % 3 == 0][:50], 1)  # rises only
        self.put(a, b)
        r = self.run_("check")
        self.assertFalse(r["check"]["stop"])
        self.assertNotIn("seeds", r)

    def test_stop_on_base_task_sign(self):
        a = start()
        ts = [t for t in UNITS["base"][BASES[3]] if a[t]][:9]  # 9 discordant, all A-only: 9^2 >= 9 x 9
        self.put(a, flip(a, ts, 0))
        r = self.run_("check")
        self.assertTrue(r["check"]["stop"])
        self.assertEqual(r["check"]["false_positives"]["base"]["decline"], [BASES[3]])

    def test_no_stop_when_mixed(self):
        a = start()
        base = UNITS["base"][BASES[3]]
        lose = [t for t in base if a[t]][:9]
        gain = [t for t in base if not a[t]][:3]  # D = 12, drop 6, 36 < 108
        self.put(a, flip(flip(a, lose, 0), gain, 1))
        self.assertFalse(self.run_("check")["check"]["stop"])


class Inputs(Case):
    def errors_for(self, **kw):
        a = start()
        write_eval(self.a_dir, a, **kw.pop("a_kw", {}))
        write_eval(self.res / "20261217-sp350-init-b", a, **kw.pop("b_kw", {}))
        write_eval(self.res / "20261220-s0-u60", a, **{"ckpt_path": ckpt(0), **kw.pop("x_kw", {})})
        return self.run_()

    def test_wrong_criterion(self):
        r = self.errors_for(b_kw={"criterion": judge.CRITERION.replace("350", "658")})
        self.assertIsNone(r["check"])
        self.assertTrue(any("성공 기준" in e for e in r["errors"]))

    def test_no_restore(self):
        r = self.errors_for(x_kw={"lp_initstate": 0})
        self.assertIsNone(r["seeds"][0])

    def test_wrong_seed_checkpoint(self):
        r = self.errors_for(x_kw={"ckpt_path": ckpt(1)})
        self.assertIsNone(r["seeds"][0])
        self.assertTrue(any("60회 체크포인트" in e for e in r["errors"]))

    def test_retried_seed_name_accepted(self):
        r = self.errors_for(x_kw={"ckpt_path": ckpt(0, "r2")})
        self.assertIsNotNone(r["seeds"][0])

    def test_start_with_checkpoint(self):
        r = self.errors_for(b_kw={"ckpt_path": ckpt(0)})
        self.assertIsNone(r["check"])

    def test_missing_task_and_exit(self):
        r = self.errors_for(x_kw={"drop": 1})
        self.assertTrue(any("누락" in e for e in r["errors"]))
        self.tearDown(); self.setUp()
        r = self.errors_for(a_kw={"exit_code": 1})
        self.assertFalse(r["decided"])

    def test_image_warning(self):
        r = self.errors_for(x_kw={"image_id": "sha256:other"})
        self.assertTrue(r["warnings"])


if __name__ == "__main__":
    unittest.main()
