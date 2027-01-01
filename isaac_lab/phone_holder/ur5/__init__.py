# Copyright (c) 2022-2025, The Isaac Lab Project Developers.
# All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

import gymnasium as gym

# moves the phone through the five positions
gym.register(
    id="Isaac-PhoneHolder-UR5-IK-Abs-v0",
    entry_point="isaaclab.envs:ManagerBasedRLEnv",
    kwargs={"env_cfg_entry_point": f"{__name__}.ik_abs_env_cfg:UR5PhoneHolderEnvCfg"},
    disable_env_checker=True,
)

# drives the arm by hand, to find new positions
gym.register(
    id="Isaac-PhoneHolder-UR5-Teleop-v0",
    entry_point="isaaclab.envs:ManagerBasedRLEnv",
    kwargs={"env_cfg_entry_point": f"{__name__}.ik_del_cfg:UR5PhoneHolderTeleop"},
    disable_env_checker=True,
)
