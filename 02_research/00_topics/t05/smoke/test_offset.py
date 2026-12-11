"""Checks for offset.py (numpy only). Run inside the image: python -m unittest test_offset -v"""

import unittest

import numpy as np

from offset import first_close_step, kept_steps, offset_profile, shifted_actions, task_direction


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


if __name__ == "__main__":
    unittest.main()
