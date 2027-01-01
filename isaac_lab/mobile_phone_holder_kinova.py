# Copyright (c) 2022-2025, The Isaac Lab Project Developers.
# All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

"""
Move a Kinova Gen3 that holds a phone through five viewing positions, in front of a person in a power wheelchair.

The order of the positions is set by a state machine, which runs on the GPU with Warp.
"""

####
# Finite state machine setup
####
import argparse

from isaaclab.app import AppLauncher

# add argparse arguments
parser = argparse.ArgumentParser(description="Move a Kinova Gen3 through five phone viewing positions.")
parser.add_argument(
    "--disable_fabric", action="store_true", default=False, help="Disable fabric and use USD I/O operations."
)
parser.add_argument("--num_envs", type=int, default=None, help="Number of environments to simulate.")
# append AppLauncher cli args
AppLauncher.add_app_launcher_args(parser)
# parse the arguments
args_cli = parser.parse_args()

# launch omniverse app
app_launcher = AppLauncher(headless=args_cli.headless)
simulation_app = app_launcher.app

#####
# Finite state machine main code
#####
import gymnasium as gym
import torch
from collections.abc import Sequence

import warp as wp

from isaaclab_tasks.utils.parse_cfg import parse_env_cfg

from phone_holder.kinova.kinova_phoneholder_env_cfg import KinovaPhoneHolderTemplateEnvCfg

# initialize warp
wp.init()


class KinovaPhoneHolderState:
    """The five phone positions, in order."""

    UNLOCK_PHONE_POSITION = wp.constant(0)
    TOP_PHONE_POSITION = wp.constant(1)
    DOWN_PHONE_POSITION = wp.constant(2)
    RIGHT_PHONE_POSITION = wp.constant(3)
    LEFT_PHONE_POSITION = wp.constant(4)


class KinovaPhoneHolderWaitTime:
    """Additional wait times (in s) for states for before switching."""
    UNLOCK_PHONE_POSITION = wp.constant(3.0)
    TOP_PHONE_POSITION = wp.constant(5.0)
    DOWN_PHONE_POSITION = wp.constant(3.0)
    RIGHT_PHONE_POSITION = wp.constant(3.0)
    LEFT_PHONE_POSITION = wp.constant(3.0)


@wp.func
def distance_below_threshold(current_pos: wp.vec3, desired_pos: wp.vec3, threshold: float) -> bool:
    return wp.length(current_pos - desired_pos) < threshold


@wp.kernel
def infer_state_machine(
    dt: wp.array(dtype=float),
    sm_state: wp.array(dtype=int),
    sm_wait_time: wp.array(dtype=float),
    ee_pose: wp.array(dtype=wp.transform),
    object_pose: wp.array(dtype=wp.transform),
    des_object_pose: wp.array(dtype=wp.transform),
    DOWN_PHONE_POSITION_pose: wp.array(dtype=wp.transform),
    RIGHT_PHONE_POSITION_pose: wp.array(dtype=wp.transform),
    left_object_pose: wp.array(dtype=wp.transform),
    des_ee_pose: wp.array(dtype=wp.transform),
    gripper_state: wp.array(dtype=float),
    offset: wp.array(dtype=wp.transform),
    position_threshold: float,
):
    # retrieve thread id
    tid = wp.tid()
    # retrieve state machine state
    state = sm_state[tid]
    # decide next state
    if state == KinovaPhoneHolderState.UNLOCK_PHONE_POSITION:
        des_ee_pose[tid] = object_pose[tid]
        if distance_below_threshold(
            wp.transform_get_translation(ee_pose[tid]),
            wp.transform_get_translation(des_ee_pose[tid]),
            position_threshold,
        ):
            if sm_wait_time[tid] >= KinovaPhoneHolderWaitTime.UNLOCK_PHONE_POSITION:
                # move to next state and reset wait time
                sm_state[tid] = KinovaPhoneHolderState.TOP_PHONE_POSITION
                sm_wait_time[tid] = 0.0
    elif state == KinovaPhoneHolderState.TOP_PHONE_POSITION:
        des_ee_pose[tid] = des_object_pose[tid]
        if distance_below_threshold(
            wp.transform_get_translation(ee_pose[tid]),
            wp.transform_get_translation(des_ee_pose[tid]),
            position_threshold,
        ):
            # wait for a while
            if sm_wait_time[tid] >= KinovaPhoneHolderWaitTime.TOP_PHONE_POSITION:
                # move to next state and reset wait time
                sm_state[tid] = KinovaPhoneHolderState.DOWN_PHONE_POSITION
                sm_wait_time[tid] = 0.0
    elif state == KinovaPhoneHolderState.DOWN_PHONE_POSITION:
        des_ee_pose[tid] = DOWN_PHONE_POSITION_pose[tid]
        if distance_below_threshold(
            wp.transform_get_translation(ee_pose[tid]),
            wp.transform_get_translation(des_ee_pose[tid]),
            position_threshold,
        ):
            # wait for a while
            if sm_wait_time[tid] >= KinovaPhoneHolderWaitTime.DOWN_PHONE_POSITION:
                # move to next state and reset wait time
                sm_state[tid] = KinovaPhoneHolderState.RIGHT_PHONE_POSITION
                sm_wait_time[tid] = 0.0
    elif state == KinovaPhoneHolderState.RIGHT_PHONE_POSITION:
        des_ee_pose[tid] = RIGHT_PHONE_POSITION_pose[tid]
        if distance_below_threshold(
            wp.transform_get_translation(ee_pose[tid]),
            wp.transform_get_translation(des_ee_pose[tid]),
            position_threshold,
        ):
            # wait for a while
            if sm_wait_time[tid] >= KinovaPhoneHolderWaitTime.RIGHT_PHONE_POSITION:
                # move to next state and reset wait time
                sm_state[tid] = KinovaPhoneHolderState.LEFT_PHONE_POSITION
                sm_wait_time[tid] = 0.0
    elif state == KinovaPhoneHolderState.LEFT_PHONE_POSITION:
        des_ee_pose[tid] = left_object_pose[tid]
        if distance_below_threshold(
            wp.transform_get_translation(ee_pose[tid]),
            wp.transform_get_translation(des_ee_pose[tid]),
            position_threshold,
        ):
            # wait for a while
            if sm_wait_time[tid] >= KinovaPhoneHolderWaitTime.LEFT_PHONE_POSITION:
                # move to next state and reset wait time
                sm_state[tid] = KinovaPhoneHolderState.TOP_PHONE_POSITION
                sm_wait_time[tid] = 0.0

    # increment wait time
    sm_wait_time[tid] = sm_wait_time[tid] + dt[tid]


class KinovaPhoneHolder:
    """State machine for a Kinova mobile phone holder

    The state machine is implemented as a warp kernel. It takes in the current state of
    the robot's end-effector and the object, and outputs the desired state of the robot's
    end-effector and the gripper. The state machine is implemented as a finite state
    machine with the following states:
    1. Unlock phone position
    2. Up phone position
    3. Down phone position
    4. Right phone position
    5. Left phone position
    """

    # change the position threshold as needed
    def __init__(self, dt: float, num_envs: int, device: torch.device | str = "cpu", position_threshold=0.05):
        """Initialize the state machine.

        Args:
            dt: The environment time step.
            num_envs: The number of environments to simulate.
            device: The device to run the state machine on.
        """
        # save parameters
        self.dt = float(dt)
        self.num_envs = num_envs
        self.device = device
        self.position_threshold = position_threshold
        # initialize state machine
        self.sm_dt = torch.full((self.num_envs,), self.dt, device=self.device)
        self.sm_state = torch.full((self.num_envs,), 0, dtype=torch.int32, device=self.device)
        self.sm_wait_time = torch.zeros((self.num_envs,), device=self.device)

        # desired state
        self.des_ee_pose = torch.zeros((self.num_envs, 7), device=self.device)
        self.des_gripper_state = torch.full((self.num_envs,), 0.0, device=self.device)

        # approach above object offset
        self.offset = torch.zeros((self.num_envs, 7), device=self.device)
        self.offset[:, 2] = 0.1
        self.offset[:, -1] = 1.0  # warp expects quaternion as (x, y, z, w)

        # convert to warp
        self.sm_dt_wp = wp.from_torch(self.sm_dt, wp.float32)
        self.sm_state_wp = wp.from_torch(self.sm_state, wp.int32)
        self.sm_wait_time_wp = wp.from_torch(self.sm_wait_time, wp.float32)
        self.des_ee_pose_wp = wp.from_torch(self.des_ee_pose, wp.transform)
        self.des_gripper_state_wp = wp.from_torch(self.des_gripper_state, wp.float32)
        self.offset_wp = wp.from_torch(self.offset, wp.transform)

    def reset_idx(self, env_ids: Sequence[int] = None):
        """Reset the state machine."""
        if env_ids is None:
            env_ids = slice(None)
        self.sm_state[env_ids] = 0
        self.sm_wait_time[env_ids] = 0.0

    def compute(
            self,
            ee_pose: torch.Tensor,
            object_pose: torch.Tensor,
            des_object_pose: torch.Tensor,
            down_pose: torch.Tensor,
            right_pose: torch.Tensor,
            left_pose: torch.Tensor,
    ) -> torch.Tensor:
        """Compute the desired state of the robot's end-effector and the gripper."""
        # convert all transformations from (w, x, y, z) to (x, y, z, w)
        ee_pose = ee_pose[:, [0, 1, 2, 4, 5, 6, 3]]
        object_pose = object_pose[:, [0, 1, 2, 4, 5, 6, 3]]
        des_object_pose = des_object_pose[:, [0, 1, 2, 4, 5, 6, 3]]
        down_pose = down_pose[:, [0, 1, 2, 4, 5, 6, 3]]
        right_pose = right_pose[:, [0, 1, 2, 4, 5, 6, 3]]
        left_pose = left_pose[:, [0, 1, 2, 4, 5, 6, 3]]

        # convert to warp
        ee_pose_wp = wp.from_torch(ee_pose.contiguous(), wp.transform)
        object_pose_wp = wp.from_torch(object_pose.contiguous(), wp.transform)
        des_object_pose_wp = wp.from_torch(des_object_pose.contiguous(), wp.transform)
        DOWN_PHONE_POSITION_pose_wp = wp.from_torch(down_pose.contiguous(), wp.transform)
        RIGHT_PHONE_POSITION_pose_wp = wp.from_torch(right_pose.contiguous(), wp.transform)
        left_object_pose_wp = wp.from_torch(left_pose.contiguous(), wp.transform)

        # run state machine
        wp.launch(
            kernel=infer_state_machine,
            dim=self.num_envs,
            inputs=[
                self.sm_dt_wp,
                self.sm_state_wp,
                self.sm_wait_time_wp,
                ee_pose_wp,
                object_pose_wp,
                des_object_pose_wp,
                DOWN_PHONE_POSITION_pose_wp,
                RIGHT_PHONE_POSITION_pose_wp,
                left_object_pose_wp,
                self.des_ee_pose_wp,
                self.des_gripper_state_wp,
                self.offset_wp,
                self.position_threshold,
            ],
            device=self.device,
        )

        # convert transformations back to (w, x, y, z)
        des_ee_pose = self.des_ee_pose[:, [0, 1, 2, 6, 3, 4, 5]]
        # convert to torch
        return torch.cat([des_ee_pose, self.des_gripper_state.unsqueeze(-1)], dim=-1)


def main():
    # parse configuration
    env_cfg: KinovaPhoneHolderTemplateEnvCfg = parse_env_cfg(
        "Isaac-PhoneHolder-Kinova-IK-Abs-v0",
        device=args_cli.device,
        num_envs=args_cli.num_envs,
        use_fabric=not args_cli.disable_fabric,
    )
    # create environment
    env = gym.make("Isaac-PhoneHolder-Kinova-IK-Abs-v0", cfg=env_cfg)
    # reset environment at start
    env.reset()

    # create action buffers (position + quaternion)
    actions = torch.zeros(env.unwrapped.action_space.shape, device=env.unwrapped.device)
    actions[:, 3] = 1.0
    # desired object orientation (we only do position control of object)
    desired_orientation = torch.zeros((env.unwrapped.num_envs, 4), device=env.unwrapped.device)
    desired_orientation[:, 1] = 1.0
    # create state machine
    pick_sm = KinovaPhoneHolder(
        env_cfg.sim.dt * env_cfg.decimation, env.unwrapped.num_envs, env.unwrapped.device, position_threshold=0.05
    )

    # Main mobile phone holder poses: x, y, z in metres, then the rotation as a quaternion (w, x, y, z)
    def pose(*values):
        return torch.tensor([values], device=env.unwrapped.device).repeat(env.unwrapped.num_envs, 1)

    unlock_pose = pose(0.4642, 0.0981, 0.5104, -0.4607, -0.5588, -0.4895, 0.4857)
    up_pose = pose(0.4362, 0.0536, 0.6158, -0.3870, -0.6084, -0.5791, 0.3805)
    down_pose = pose(0.4354, 0.0168, 0.4811, -0.5618, -0.3978, -0.4502, 0.5688)
    right_pose = pose(0.5655, -0.0420, 0.5268, -0.3841, -0.5750, -0.4248, 0.5843)
    left_pose = pose(0.2005, 0.0775, 0.5154, -0.5958, -0.3056, -0.6856, 0.2857)

    # Used to print how close the arm gets to each position
    names = ["Unlock", "Reading above", "Reading below", "Reading from the right", "Reading from the left"]
    state = 0

    while simulation_app.is_running():
        # run everything in inference mode
        with torch.inference_mode():
            # step environment
            dones = env.step(actions)[-2]

            # check if sm is complete
            if dones.any():
                # stop after one round
                print(report, flush=True)
                break

            # observations
            # -- end-effector frame, used to find locations relative to ee
            ee_frame_sensor = env.unwrapped.scene["ee_frame"]
            tcp_rest_position = ee_frame_sensor.data.target_pos_w[..., 0, :].clone() - env.unwrapped.scene.env_origins
            tcp_rest_orientation = ee_frame_sensor.data.target_quat_w[..., 0, :].clone()

            # simulate poses
            actions = pick_sm.compute(
                torch.cat([tcp_rest_position, tcp_rest_orientation], dim=-1),
                unlock_pose,
                up_pose,
                down_pose,
                right_pose,
                left_pose,
            )

            # report the first arm each time it moves on
            x, y, z = tcp_rest_position[0].tolist()
            gap = 100 * torch.norm(actions[0, :3] - tcp_rest_position[0]).item()
            report = f"{names[state]}: gripper at x {x:.2f}, y {y:.2f}, z {z:.2f} m, {gap:.1f} cm from its target"
            if pick_sm.sm_state[0] != state:
                print(report, flush=True)
                state = int(pick_sm.sm_state[0])

    # close the environment
    env.close()


if __name__ == "__main__":
    main()
    simulation_app.close()
