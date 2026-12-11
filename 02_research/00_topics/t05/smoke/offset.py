"""BS-003 §7 offset trajectory and action correction (numpy only, no simulator).

Definitions follow BS-003 §7 (pre-registered 2026-12-11):
  t_g      first step at which the gripper command turns to close (LIBERO: -1 open, +1 close)
  δ(t)     δ · u · min(1, t / t_g): grows linearly until t_g, then stays at δ · u
  u        horizontal unit vector perpendicular to the gripper closing axis at t_g, one per task
  actions  a'_t[:3] = a_t[:3] + (δ(next) - δ(t)) / s, s = OSC position scale (m per action unit)
"""

from __future__ import annotations

import numpy as np

NOOP_THRESHOLD = 1e-4  # same rule as the OpenVLA LIBERO regeneration (norm of the 6-D arm part)


def first_close_step(gripper_actions: np.ndarray, min_hold: int = 3) -> int:
    """First t where the gripper command switches to close and stays closed for min_hold steps."""
    closed = np.asarray(gripper_actions, dtype=float) > 0.0
    for t in range(len(closed) - min_hold + 1):
        if closed[t] and (t == 0 or not closed[t - 1]) and closed[t : t + min_hold].all():
            return t
    raise ValueError("no gripper close held for %d steps" % min_hold)


def offset_profile(num_steps: int, t_g: int, delta_m: float, u: np.ndarray) -> np.ndarray:
    """(T, 3) world-frame offsets δ(t) for t = 0..T-1."""
    u = np.asarray(u, dtype=float)
    if abs(np.linalg.norm(u) - 1.0) > 1e-6 or abs(u[2]) > 1e-9:
        raise ValueError("u must be a horizontal unit vector, got %s" % u)
    t = np.arange(num_steps, dtype=float)
    ramp = np.ones(num_steps) if t_g == 0 else np.minimum(1.0, t / t_g)
    return delta_m * ramp[:, None] * u[None, :]


def task_direction(closing_axes: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Task-level u from the demos' closing axes at t_g.

    closing_axes: (N, 3), one per demo (left pad minus right pad). The two fingers are symmetric,
    so an axis has no sign; the mean axis is the principal eigenvector of sum(c c^T) of the
    horizontal parts. u = z × mean axis, with the sign fixed so that u_x >= 0 (u_y >= 0 if u_x = 0).
    Returns u and, per demo, the angle in degrees between that demo's own perpendicular and u.
    """
    c = np.asarray(closing_axes, dtype=float)[:, :2]
    norms = np.linalg.norm(c, axis=1)
    if (norms < 1e-9).any():
        raise ValueError("closing axis with no horizontal component (gripper pointing sideways?)")
    c = c / norms[:, None]
    eigval, eigvec = np.linalg.eigh(c.T @ c)
    m = eigvec[:, int(np.argmax(eigval))]
    u = np.array([-m[1], m[0], 0.0])
    if u[0] < 0 or (u[0] == 0 and u[1] < 0):
        u = -u
    per_demo = np.stack([-c[:, 1], c[:, 0]], axis=1)
    angles = np.degrees(np.arccos(np.clip(np.abs(per_demo @ u[:2]), 0.0, 1.0)))
    return u, angles


def kept_steps(actions: np.ndarray, drop_noops: bool) -> np.ndarray:
    """Indices of steps to keep. A no-op has a near-zero arm command and an unchanged gripper."""
    actions = np.asarray(actions, dtype=float)
    if not drop_noops:
        return np.arange(len(actions))
    keep = []
    for t, a in enumerate(actions):
        is_noop = np.linalg.norm(a[:-1]) < NOOP_THRESHOLD and t > 0 and a[-1] == actions[t - 1][-1]
        if not is_noop:
            keep.append(t)
    return np.asarray(keep, dtype=int)


def shifted_actions(actions: np.ndarray, offsets: np.ndarray, keep: np.ndarray,
                    pos_scale: np.ndarray, limit: float = 1.0) -> tuple[np.ndarray, dict]:
    """Actions of the kept steps with the offset increment added to the position part.

    The increment of kept step k_j runs to the next kept step k_{j+1} (dropped no-ops in between
    are covered); the last kept step gets δ(T-1) - δ(k_last). Values beyond ±limit are clipped,
    as the OSC controller clips its input; the count and the largest excess are returned.
    """
    actions = np.asarray(actions, dtype=float)
    offsets = np.asarray(offsets, dtype=float)
    keep = np.asarray(keep, dtype=int)
    nxt = np.append(keep[1:], len(actions) - 1)
    increment = offsets[nxt] - offsets[keep]
    out = actions[keep].copy()
    out[:, :3] += increment / np.asarray(pos_scale, dtype=float)[None, :]
    excess = np.abs(out[:, :3]) - limit
    stats = {"n_clipped": int((excess > 0).sum()), "max_excess": float(max(0.0, excess.max(initial=0.0)))}
    out[:, :3] = np.clip(out[:, :3], -limit, limit)
    return out, stats
