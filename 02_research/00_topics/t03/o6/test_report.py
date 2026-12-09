"""Synthetic-data tests for report.py (stdlib unittest). No real result is read.

  python3 test_report.py
"""
import ast
import csv
import json
import math
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

import report as R

J = R.J
BASE = [45, 40, 30, 25, 20, 48, 35, 30, 10, 46]       # per 50, both SFT evals
FINAL = [50, 50, 45, 45, 40, 50, 48, 45, 30, 48]      # u60 of a seed without collapse
CURVE9 = {10: 46, 20: 40, 30: 20, 40: 10, 50: 10, 60: 10}  # seed 0 task 9: onset 30 (20 < 46/2)


def ok_meta(d: Path):
    (d / "run_meta.json").write_text(json.dumps({"exit_code": 0}))


def write_eval(root: Path, name: str, succ, date="20261210"):
    d = root / f"{date}-{name}"
    d.mkdir(parents=True)
    with open(d / "episodes.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["task_id", "trial_id", "success", "success_criterion", "failure_code"])
        for t in J.TASKS:
            for k in range(50):
                ok = int(k < succ[t])
                w.writerow([t, k, ok, J.CRITERION, "" if ok else "unclassified"])
    ok_meta(d)


def stage1(root: Path, base=BASE, final=FINAL, collapse=True):
    write_eval(root, "sft-a", base)
    write_eval(root, "sft-b", base)
    for s in J.SEEDS:
        for u in J.CURVE_UPDATES:
            succ = list(final)
            if s == 0 and collapse:
                succ[9] = CURVE9[u]
            write_eval(root, f"s{s}-u{u}", succ)


def analytic_grad(M, t, n=13):
    """o6_grad.json whose estimators give exactly <mu_k, mu_j> = M[k][j] and tr Sigma_k = t[k]."""
    T = len(t)
    groups = [{"task": k, "segment": "u10" if i % 2 else "u20", "filtered": False,
               "sqnorm": M[k][k] + t[k], "approx_kl_mean": 1e-3} for k in range(T) for i in range(n)]
    S = [[n * n * M[k][j] + (n * t[k] if j == k else 0.0) for j in range(T)] for k in range(T)]
    G = [[M[a["task"]][b["task"]] + (t[a["task"]] if ia == ib else 0.0) for ib, b in enumerate(groups)]
         for ia, a in enumerate(groups)]
    return {"groups": groups, "n": [n] * T, "S_gram": S, "sketch_gram": G, "updates_done": 8}


def m_h1():   # tasks 0-8 share direction u, task 9 points along -u; SNR 1
    return [[(1.0 if (k == 9) == (j == 9) else -1.0) for j in range(10)] for k in range(10)], [1.0] * 10


def m_h2():   # orthogonal, tiny means; SNR 0.01, cos 0
    return [[0.01 if k == j else 0.0 for j in range(10)] for k in range(10)], [1.0] * 10


def m_none():  # orthogonal, SNR 1
    return [[1.0 if k == j else 0.0 for j in range(10)] for k in range(10)], [1.0] * 10


def kl_dir(d: Path, c9=5.0, z=0.8):
    d.mkdir()
    ok_meta(d)
    cols = [f"{p}_s{s}_{u}" for s in J.SEEDS for p in ("w", "c") for u in J.CURVE_UPDATES]
    with open(d / "o6_kl_pid1.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["call", "row", "task", "step", "sigma", "z_abs"] + cols)
        for t in J.TASKS:
            for rep in range(3):
                vals = [c9 if (c == "c_s0_60" and t == 9) else 0.1 * (t + 1) for c in cols]
                w.writerow([rep, t, t, 3, 0.2, z] + vals)
    mod = lambda changed: {"m.a": {"numel": 100, "changed": changed[0], "sq_diff": 1.0, "sq_norm": 100.0},
                           "m.b": {"numel": 100, "changed": changed[1], "sq_diff": 1.0, "sq_norm": 100.0},
                           "m.c": {"numel": 100, "changed": changed[2], "sq_diff": 1.0, "sq_norm": 100.0}}
    meta = {"dtypes": {"sft": ["torch.bfloat16"], "s0u10": ["torch.bfloat16"]},
            "head_movement_from_sft": {f"s{s}u{u}": mod((90, 5, 5)) for s in J.SEEDS for u in J.CURVE_UPDATES}}
    (d / "o6_kl_meta_pid1.json").write_text(json.dumps(meta))


class Helpers(unittest.TestCase):
    def test_fisher(self):
        self.assertAlmostEqual(R.fisher_two_sided(10, 10, 0, 10), 2 / math.comb(20, 10))
        self.assertAlmostEqual(R.fisher_two_sided(5, 10, 5, 10), 1.0)
        self.assertAlmostEqual(R.fisher_two_sided(7, 10, 2, 10), 0.069779, places=5)

    def test_onset_and_window(self):
        base = (92, 100)
        self.assertEqual(R.onset({u: (v, 50) for u, v in CURVE9.items()}, base), 30)
        self.assertIsNone(R.onset({10: (46, 50), 20: None, 30: (1, 50)}, base))
        self.assertEqual(R.window_ckpts(30), [10, 20])
        self.assertEqual(R.window_ckpts(10), [0])
        self.assertEqual(R.window_run(0, 10), "grad-n10")
        self.assertEqual(R.window_run(2, 40), "grad-s2-n40")

    def test_window_stats_exact(self):
        M, t = m_h1()
        g = analytic_grad(M, t)
        sq = [0.0] * 10
        for gr in g["groups"]:
            sq[gr["task"]] += gr["sqnorm"]
        st = R.window_stats(g["S_gram"], sq, g["n"])
        for k in range(10):
            self.assertAlmostEqual(st["musq"][k], 1.0)
            self.assertAlmostEqual(st["trS"][k], 1.0)
            self.assertAlmostEqual(st["snr"][k], 1.0)
        self.assertAlmostEqual(st["cos_with_others"][9], -1.0)
        self.assertAlmostEqual(st["cos_with_others"][0], (8 * 1.0 - 1.0) / 9)

    def test_bootstrap_unbiased_on_exact_data(self):
        # every resample of the analytic data has the same within-task cross products, so each draw is exact
        g = analytic_grad(*m_h1())
        ci = R.bootstrap(g["sketch_gram"], [gr["task"] for gr in g["groups"]], 10, boot=50)
        for k in range(10):
            self.assertAlmostEqual(ci["snr"][k][0], 1.0)
            self.assertAlmostEqual(ci["snr"][k][1], 1.0)
        self.assertAlmostEqual(ci["cos_with_others"][9][0], -1.0)
        self.assertAlmostEqual(ci["cos_with_others"][9][1], -1.0)

    def test_bootstrap_deterministic(self):
        g = analytic_grad(*m_h2(), n=4)
        tasks = [gr["task"] for gr in g["groups"]]
        self.assertEqual(R.bootstrap(g["sketch_gram"], tasks, 10, boot=20),
                         R.bootstrap(g["sketch_gram"], tasks, 10, boot=20))

    def test_f_window(self):
        m = {"x": {"numel": 10, "changed": 9}, "y": {"numel": 10, "changed": 1}, "z": {"numel": 80, "changed": 0}}
        self.assertEqual(R.f_window(m)["label"], "성립")
        m = {f"m{i}": {"numel": 10, "changed": 10} for i in range(10)}
        self.assertEqual(R.f_window(m)["label"], "불성립")
        self.assertEqual(R.f_window({"x": {"numel": 10, "changed": None}})["label"], "판정 불가")
        self.assertEqual(R.f_window({"x": {"numel": 10, "changed": 0}})["label"], "판정 불가")

    def test_overall(self):
        self.assertEqual(R.overall(["성립", "성립", "판정 불가"]), "성립")
        self.assertEqual(R.overall(["성립", "불성립"]), "일부")
        self.assertEqual(R.overall(["판정 불가"]), "판정 불가")


class EndToEnd(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.s1, self.o6 = root / "stage1", root / "o6"
        self.s1.mkdir()
        self.o6.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def _gate_runs(self, sde_task9_u60):
        write_eval(self.o6, "sde-sft", BASE)
        succ = list(FINAL)
        succ[9] = sde_task9_u60
        write_eval(self.o6, "sde-s0-u60", succ)

    def _measure(self, grad, c9=5.0, z=0.8):
        kl_dir(self.o6 / "20261211-kl-sft", c9, z)
        d = self.o6 / "20261211-grad-s0-n30"
        d.mkdir()
        ok_meta(d)
        (d / "o6_grad.json").write_text(json.dumps(analytic_grad(*grad)))
        m = self.o6 / "20261211-moved"
        m.mkdir()
        ok_meta(m)
        uniform = {f"mod{i}": {"numel": 10, "changed": 10} for i in range(10)}
        (m / "moved.json").write_text(json.dumps({"windows": [
            {"seed": 0, "from": 10, "to": 20, "parts": {"vlm": {"changed": 0}}, "modules": uniform}]}))

    def test_not_eligible_without_collapse(self):
        stage1(self.s1, collapse=False)
        rep = R.build(self.s1, self.o6)
        self.assertFalse(rep["stage1"]["eligible"])
        self.assertEqual(R.plan(rep, self.o6), [])
        R.render(rep)

    def test_high_baseline_goes_to_user(self):
        stage1(self.s1, base=[49] * 10, final=[50] * 10)
        rep = R.build(self.s1, self.o6)
        self.assertFalse(rep["stage1"]["eligible"])
        self.assertIn("사용자가 정한다", rep["stage1"]["why"])

    def test_gate_missing_then_plan(self):
        stage1(self.s1)
        rep = R.build(self.s1, self.o6)
        self.assertIn("관문 입력 누락", rep["stop"])
        names = [n for n, _, _ in R.plan(rep, self.o6)]
        self.assertEqual(names, ["moved", "test", "sde-sft", "sde-s0-u60"])

    def test_gate_stops_on_sampler_mismatch(self):
        stage1(self.s1)
        self._gate_runs(sde_task9_u60=40)       # SDE 40/50 vs ODE 10/50
        rep = R.build(self.s1, self.o6)
        self.assertEqual(rep["gate"]["rows"][0]["label"], "표집기 불일치")
        self.assertTrue(rep["gate"]["stop"])
        self.assertNotIn("e", rep)
        R.render(rep)

    def test_h1_pattern_predicts_no_single_task_collapse(self):
        stage1(self.s1)
        self._gate_runs(sde_task9_u60=8)
        self._measure(m_h1())
        rep = R.build(self.s1, self.o6)
        self.assertEqual(rep["onsets"][(0, 9)], 30)
        plan = R.plan(rep, self.o6)
        self.assertEqual([n for n, _, _ in plan][-2:], ["kl-sft", "grad-s0-n30"])
        self.assertTrue(all(done for n, _, done in plan if n in ("kl-sft", "grad-s0-n30", "sde-sft")))
        self.assertEqual(rep["e"]["overall"], "성립")
        self.assertEqual(rep["bc"]["b_overall"], "불성립")
        self.assertEqual(rep["bc"]["c_overall"], "성립")
        self.assertIn("O3", rep["next"])
        self.assertIn("붕괴하지 않는다고 예측", rep["next"])
        self.assertEqual(rep["f"]["overall"], "일부")    # head 0->10 concentrated, 10->20 uniform
        self.assertTrue(rep["f"]["vlm_identical"])
        json.dumps(R.to_json(rep), ensure_ascii=False)
        self.assertIn("**c: 성립**", R.render(rep))

    def test_h2_pattern_predicts_single_task_collapse(self):
        stage1(self.s1)
        self._gate_runs(sde_task9_u60=8)
        self._measure(m_h2(), c9=0.01)
        rep = R.build(self.s1, self.o6)
        self.assertEqual(rep["e"]["overall"], "불성립")
        self.assertEqual(rep["bc"]["b_overall"], "성립")
        self.assertEqual(rep["bc"]["c_overall"], "불성립")
        self.assertIn("O3", rep["next"])
        self.assertIn("비슷하게 하락한다고 예측", rep["next"])
        self.assertIn("§3 식을 다시 쓴다", R.render(rep))

    def test_neither_makes_no_prediction(self):
        stage1(self.s1)
        self._gate_runs(sde_task9_u60=8)
        self._measure(m_none())
        rep = R.build(self.s1, self.o6)
        self.assertIn("예측하지 않는다", rep["next"])

    def test_failed_head_check_blocks_e(self):
        stage1(self.s1)
        self._gate_runs(sde_task9_u60=8)
        self._measure(m_h1(), z=1.5)
        rep = R.build(self.s1, self.o6)
        self.assertTrue(rep["e"]["overall"].startswith("판정 안 함"))


class RunNames(unittest.TestCase):
    """Every copy of the per-seed training run names equals TRAIN in ../smoke/queue.sh."""
    HERE = Path(__file__).resolve().parent
    BASH_TRAIN = re.compile(r"^declare -A TRAIN=\((.*)\)$", re.M)

    def bash_train(self, text):
        return {int(k): v for k, v in re.findall(r"\[(\d+)\]=(\w+)", self.BASH_TRAIN.search(text).group(1))}

    def test_copies_match_queue(self):
        queue = self.bash_train((self.HERE.parent / "smoke" / "queue.sh").read_text())
        self.assertEqual(sorted(queue), [0, 1, 2])
        self.assertEqual(R.TRAIN, queue)
        for f in ("moved.py", "pyshim/sitecustomize.py"):
            m = re.search(r"^TRAIN = (\{.*?\})", (self.HERE / f).read_text(), re.M)
            self.assertEqual(ast.literal_eval(m.group(1)), queue, f)
        self.assertEqual(self.bash_train((self.HERE / "inside.sh").read_text()), queue)
        for f in ("report.py", "moved.py", "pyshim/sitecustomize.py", "inside.sh"):
            text = (self.HERE / f).read_text()
            self.assertNotIn("s{s}r2", text, f)
            self.assertNotIn("s{S}r2", text, f)
        self.assertIn("/s1r3/", R.CKPT60.format(run=R.TRAIN[1]))

    def test_inside_ckpt(self):
        keep = ("declare -A TRAIN=", "CK=", "ckpt() ")
        lines = [ln for ln in (self.HERE / "inside.sh").read_text().splitlines() if ln.startswith(keep)]
        self.assertEqual(len(lines), 3)
        run = lambda call: subprocess.run(["bash", "-uc", "\n".join(lines + [call])], capture_output=True, text=True)
        out = run("ckpt 1 20")
        self.assertEqual(out.stdout.strip(), "/data/runs/s1r3/libero_spatial_grpo_evo1/checkpoints/"
                         "global_step_20/actor/model_state_dict/full_weights.pt")
        self.assertNotEqual(run("ckpt 3 20").returncode, 0)


if __name__ == "__main__":
    unittest.main()
