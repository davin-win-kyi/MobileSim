# Copyright (c) 2022-2025, The Isaac Lab Project Developers.
# All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

"""
Drive an arm with the keyboard to find new phone positions.

Press P to print where the gripper is, in the form that the mobile_phone_holder_*.py scripts use.
"""

import argparse

from isaaclab.app import AppLauncher

# add argparse arguments
parser = argparse.ArgumentParser(description="Drive an arm with the keyboard to find new phone positions.")
parser.add_argument("--arm", choices=["UR5", "Kinova", "Franka"], default="UR5", help="The arm to drive.")
parser.add_argument("--sensitivity", type=float, default=1.0, help="Sensitivity factor.")
# append AppLauncher cli args
AppLauncher.add_app_launcher_args(parser)
# parse the arguments
args_cli = parser.parse_args()

# launch omniverse app
app_launcher = AppLauncher(args_cli)
simulation_app = app_launcher.app

import gymnasium as gym
import torch

from isaaclab.devices import Se3Keyboard
from isaaclab_tasks.utils.parse_cfg import parse_env_cfg

import phone_holder  # noqa: F401  (adds the tasks)


def main():
    task = f"Isaac-PhoneHolder-{args_cli.arm}-Teleop-v0"
    env_cfg = parse_env_cfg(task, device=args_cli.device, num_envs=1)
    # keep going until the window is closed
    env_cfg.terminations.time_out = None
    env = gym.make(task, cfg=env_cfg).unwrapped
    env.reset()

    pressed = set()
    keyboard = Se3Keyboard(pos_sensitivity=0.05 * args_cli.sensitivity, rot_sensitivity=0.05 * args_cli.sensitivity)
    keyboard.add_callback("P", lambda: pressed.add("P"))
    keyboard.add_callback("R", lambda: pressed.add("R"))
    print(keyboard)
    print("\tPrint the position of the gripper: P")
    print("\tMove the arm back to the start: R", flush=True)

    while simulation_app.is_running():
        with torch.inference_mode():
            delta_pose, close_gripper = keyboard.advance()
            action = [*delta_pose, -1.0 if close_gripper else 1.0]
            env.step(torch.tensor([action], dtype=torch.float, device=env.device))

            if "P" in pressed:
                ee_frame = env.scene["ee_frame"].data
                position = ee_frame.target_pos_w[0, 0] - env.scene.env_origins[0]
                pose = [*position.tolist(), *ee_frame.target_quat_w[0, 0].tolist()]
                print("pose(" + ", ".join(f"{value:.4f}" for value in pose) + ")", flush=True)
            if "R" in pressed:
                env.reset()
            pressed.clear()

    env.close()


if __name__ == "__main__":
    main()
    simulation_app.close()
