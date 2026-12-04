"""One declared smoke seed: check that the native expert can solve the setup."""
import json
import time
from pathlib import Path

from environment import make_env, snapshot, instrument_controller, close_env
from prepare import write_json


def main():
    seed = json.loads(Path(__file__).with_name("protocol.json").read_text())["smoke"][0]
    report = {"seed": seed, "reset_attempts": [], "controller": [], "status": "started"}
    env = None
    start = time.time()
    try:
        env, cfg = make_env(seed, report["reset_attempts"])
        obs, _ = env.reset(env_seeds=[seed])
        report["initial"] = snapshot(env, obs)
        counter = instrument_controller(env, report["controller"])
        task = env.venv.envs[0].task
        task.play_once()
        report.update(status="completed", plan_success=bool(task.plan_success),
                      native_success=bool(task.check_success()), physics_steps=counter.steps)
    except BaseException as exc:
        report.update(status="fail", error=f"{type(exc).__name__}: {exc}")
        raise
    finally:
        report["elapsed_s"] = time.time() - start
        write_json(Path("/data/results/expert_smoke.json"), report)
        close_env(env)
        print(json.dumps({k: v for k, v in report.items() if k not in {"initial", "reset_attempts", "controller"}}))


if __name__ == "__main__":
    main()
