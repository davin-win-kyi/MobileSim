# Copyright (c) 2022-2025, The Isaac Lab Project Developers.
# All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

from isaaclab.envs import mdp
from isaaclab.markers.config import FRAME_MARKER_CFG
from isaaclab.sensors import FrameTransformerCfg
from isaaclab.sensors.frame_transformer.frame_transformer_cfg import OffsetCfg
from isaaclab.utils import configclass

from ..assets import UR5_PHONE_HOLDER_HIGH_PD_CFG, WHEELCHAIR_PERSON_CFG
from .ur5_phoneholder_env_cfg import UR5PhoneHolderTemplateEnvCfg


@configclass
class UR5PhoneHolderEnvCfg(UR5PhoneHolderTemplateEnvCfg):
    def __post_init__(self):
        # post init of parent
        super().__post_init__()

        # Set UR5 as robot
        self.scene.robot = UR5_PHONE_HOLDER_HIGH_PD_CFG.replace(prim_path="{ENV_REGEX_NS}/Robot")

        # UR5 Arm Actions
        self.actions.arm_action = mdp.JointPositionActionCfg(
            asset_name="robot", joint_names=["shoulder_pan_joint", "shoulder_lift_joint", "elbow_joint", "wrist_[1-3]_joint"], scale=0.5, use_default_offset=True
        )

        # UR5 Gripper Actions
        self.actions.gripper_action = mdp.BinaryJointPositionActionCfg(
            asset_name="robot",
            joint_names=[".*_(knuckle|finger)_.*"],
            open_command_expr={".*_(knuckle|finger)_.*": 0.04},
            close_command_expr={".*_(knuckle|finger)_.*": 0.00},
        )

        # Set the body name for the end effector
        self.commands.object_pose.body_name = "wrist_3_link"

        # Wheelchair + person scene asset
        self.scene.wheelchair_person = WHEELCHAIR_PERSON_CFG

        # Listens to the required transforms
        marker_cfg = FRAME_MARKER_CFG.copy()
        marker_cfg.markers["frame"].scale = (0.1, 0.1, 0.1)
        marker_cfg.prim_path = "/Visuals/FrameTransformer"
        self.scene.ee_frame = FrameTransformerCfg(
            prim_path="{ENV_REGEX_NS}/Robot/ur5/base_link",
            debug_vis=False,
            visualizer_cfg=marker_cfg,
            target_frames=[
                FrameTransformerCfg.FrameCfg(
                    prim_path="{ENV_REGEX_NS}/Robot/ur5/wrist_3_link",
                    name="end_effector",
                    offset=OffsetCfg(
                        pos=[0.0, 0.0, 0.1034],
                    ),
                ),
            ],
        )
