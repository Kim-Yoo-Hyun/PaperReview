# which code and which versions are loaded
import platform, mujoco, numpy, robosuite, torch
import libero.libero.benchmark as b, libero.libero.envs.env_wrapper as w
print("V", b.__file__, w.__file__)
print("V python", platform.python_version(), "robosuite", robosuite.__version__, "mujoco", mujoco.__version__, "numpy", numpy.__version__, "torch", torch.__version__)
