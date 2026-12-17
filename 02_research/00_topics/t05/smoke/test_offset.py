"""Checks for offset.py (numpy only). Run inside the image: python -m unittest test_offset -v"""

import unittest

import numpy as np

from offset import (disk_sample, first_close_step, held_runs, kept_steps, last_carry, object_shifts, offset_profile,
                    return_profile, shifted_actions, task_direction)


class OffsetTest(unittest.TestCase):
    def test_first_close_step_needs_a_held_close(self):
        g = np.array([-1, -1, 1, -1, -1, 1, 1, 1, 1])
        self.assertEqual(first_close_step(g), 5)
        with self.assertRaises(ValueError):
            first_close_step(np.array([-1, 1, -1, 1, 1]))

    def test_profile_ramps_to_t_g_then_holds(self):
        u = np.array([0.0, 1.0, 0.0])
        d = offset_profile(6, 4, 0.03, u)
        np.testing.assert_allclose(d[:, 1], [0, 0.0075, 0.015, 0.0225, 0.03, 0.03])
        np.testing.assert_allclose(d[:, [0, 2]], 0)
        np.testing.assert_allclose(offset_profile(3, 0, 0.03, u)[:, 1], 0.03)
        with self.assertRaises(ValueError):
            offset_profile(3, 1, 0.03, np.array([0.0, 0.0, 1.0]))

    def test_direction_ignores_axis_sign_and_points_to_positive_x(self):
        axes = np.array([[0.0, 1.0, 0.1], [0.0, -1.0, 0.0], [0.05, 1.0, 0.0]])
        u, angles = task_direction(axes)
        self.assertAlmostEqual(np.linalg.norm(u), 1.0)
        self.assertEqual(u[2], 0.0)
        self.assertGreater(u[0], 0.99)
        self.assertLess(angles.max(), 5.0)

    def test_actions_carry_the_increment_to_the_next_kept_step(self):
        actions = np.zeros((5, 7))
        actions[:, 0] = [0.2, 0.0, 0.2, 0.2, 0.2]
        actions[:, 6] = [-1, -1, -1, 1, 1]
        keep = kept_steps(actions, drop_noops=True)
        np.testing.assert_array_equal(keep, [0, 2, 3, 4])
        offsets = offset_profile(5, 3, 0.03, np.array([1.0, 0.0, 0.0]))
        out, stats = shifted_actions(actions, offsets, keep, np.array([0.05, 0.05, 0.05]))
        # step 0 covers δ(2) - δ(0) = 0.02 m -> 0.4 action units; step 2 covers 0.01 m -> 0.2
        np.testing.assert_allclose(out[:, 0], [0.6, 0.4, 0.2, 0.2])
        self.assertEqual(stats["n_clipped"], 0)
        np.testing.assert_array_equal(out[:, 6], actions[keep, 6])

    def test_actions_beyond_the_controller_range_are_clipped_and_counted(self):
        actions = np.zeros((3, 7))
        actions[:, 0] = 0.99
        actions[:, 6] = [-1, 1, 1]
        offsets = offset_profile(3, 1, 0.03, np.array([1.0, 0.0, 0.0]))
        out, stats = shifted_actions(actions, offsets, np.arange(3), np.array([0.05, 0.05, 0.05]))
        self.assertEqual(stats["n_clipped"], 1)
        self.assertAlmostEqual(out[0, 0], 1.0)


class StageRTest(unittest.TestCase):
    def test_last_carry_finds_the_grasp_that_reaches_the_basket(self):
        one = np.array([-1, -1, 1, 1, 1, 1, -1, -1, -1, -1])
        self.assertEqual(last_carry(one, 2), {"t_h": 2, "t_r": 6, "release_found": True, "n_grasps": 1})
        # opened and grasped again; a 2-step close (no hold) does not count as a grasp
        again = np.array([-1, 1, 1, 1, -1, -1, -1, 1, 1, -1, -1, -1, 1, 1, 1, 1, -1, -1, -1])
        self.assertEqual(held_runs(again), [(1, 4), (12, 16)])
        self.assertEqual(last_carry(again, 1), {"t_h": 12, "t_r": 16, "release_found": True, "n_grasps": 2})
        self.assertEqual(last_carry(np.array([-1, 1, 1, 1, 1, -1]), 1)["t_r"], 5)  # no held open: last step
        self.assertFalse(last_carry(np.array([-1, 1, 1, 1, 1, -1]), 1)["release_found"])
        with self.assertRaises(ValueError):
            last_carry(one, 3)

    def test_return_profile_holds_until_the_last_grasp_then_goes_back_to_zero(self):
        v = np.array([0.02, -0.04, 0.0])
        d = return_profile(9, 2, 2, 6, v)  # one grasp: decay right after t_g
        np.testing.assert_allclose(d[:, 0], [0, 0.01, 0.02, 0.015, 0.01, 0.005, 0, 0, 0])
        np.testing.assert_allclose(d[:, 1], -2 * d[:, 0])
        np.testing.assert_allclose(d[:, 2], 0)
        d = return_profile(10, 2, 5, 7, v)  # grasped again at 5: v held from t_g to t_h
        np.testing.assert_allclose(d[:, 0], [0, 0.01, 0.02, 0.02, 0.02, 0.02, 0.01, 0, 0, 0])
        np.testing.assert_allclose(return_profile(4, 0, 0, 2, v)[0], v)
        for bad in ((9, 6, 6, 6), (9, 2, 2, 9), (9, 3, 2, 6)):
            with self.assertRaises(ValueError):
                return_profile(*bad, v)
        with self.assertRaises(ValueError):
            return_profile(9, 2, 2, 6, np.array([0.0, 0.0, 0.01]))

    def test_object_waits_shifted_then_moves_with_the_gripper(self):
        v = np.array([0.03, 0.0, 0.0])
        d = return_profile(9, 3, 4, 7, v)
        o = object_shifts(d, 4, v)
        np.testing.assert_allclose(o[:5, 0], 0.03)  # on the table, at the first grasp and the second
        np.testing.assert_allclose(o[5:], d[5:])     # carried: same offset as the arm
        np.testing.assert_allclose(o[7:], 0)         # released where the demo released it

    def test_disk_sample_is_seeded_and_inside_the_radius(self):
        a = [disk_sample(np.random.default_rng([0, 3, 7]), 0.05) for _ in range(2)]
        np.testing.assert_array_equal(a[0], a[1])
        rng = np.random.default_rng(1)
        pts = np.stack([disk_sample(rng, 0.05) for _ in range(4000)])
        self.assertTrue((np.linalg.norm(pts[:, :2], axis=1) <= 0.05 + 1e-12).all())
        np.testing.assert_allclose(pts[:, 2], 0)
        # uniform in area: about a quarter of the points inside half the radius
        self.assertAlmostEqual(float((np.linalg.norm(pts[:, :2], axis=1) < 0.025).mean()), 0.25, delta=0.03)
        np.testing.assert_allclose(pts[:, :2].mean(0), 0, atol=0.003)


if __name__ == "__main__":
    unittest.main()
