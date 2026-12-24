def set_init_state(self, init_state):
    self.regenerate_obs_from_state(init_state)
    sim = self.env.sim
    for robot in self.env.robots:
        if robot.name[-1].isdigit():  # Robot Initial States task: keep the perturbed arm pose
            sim.data.qpos[robot._ref_joint_pos_indexes] = robot.init_qpos
            sim.data.qvel[robot._ref_joint_vel_indexes] = 0
    sim.forward()
    for robot in self.env.robots:  # all tasks: no controller targets left over from reset()
        robot.controller.update(force=True)
        robot.controller.update_initial_joints(robot._joint_positions)
    self._post_process()
    self._update_observables(force=True)
    return self.env._get_observations()
