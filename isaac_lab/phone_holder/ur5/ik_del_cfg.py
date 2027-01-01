# Copyright (c) 2022-2025, The Isaac Lab Project Developers.
# All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

from isaaclab.controllers.differential_ik_cfg import DifferentialIKControllerCfg
from isaaclab.envs import mdp
from isaaclab.envs.mdp.actions.actions_cfg import DifferentialInverseKinematicsActionCfg
from isaaclab.markers.config import FRAME_MARKER_CFG
from isaaclab.sensors import FrameTransformerCfg
from isaaclab.sensors.frame_transformer.frame_transformer_cfg import OffsetCfg
from isaaclab.utils import configclass

from ..assets import UR5_PHONE_HOLDER_HIGH_PD_CFG, WHEELCHAIR_PERSON_CFG
from .ur5_phoneholder_env_cfg import UR5PhoneHolderTemplateEnvCfg


@configclass
class UR5PhoneHolderTeleop(UR5PhoneHolderTemplateEnvCfg):
    def __post_init__(self):
        super().__post_init__()
        self.scene.robot = UR5_PHONE_HOLDER_HIGH_PD_CFG.replace(prim_path="{ENV_REGEX_NS}/Robot")

        # UR5 arm actions
        self.actions.arm_action = DifferentialInverseKinematicsActionCfg(
            asset_name="robot",
            joint_names=["shoulder_pan_joint", "shoulder_lift_joint", "elbow_joint", "wrist_[1-3]_joint"],
            body_name="wrist_3_link",
            controller=DifferentialIKControllerCfg(command_type="pose", use_relative_mode=True, ik_method="dls"),
            scale=0.5,
            body_offset=DifferentialInverseKinematicsActionCfg.OffsetCfg(pos=[0.0, 0.0, 0.107]),
        )

        # UR5 Gripper Actions
        self.actions.gripper_action = mdp.BinaryJointPositionActionCfg(
            asset_name="robot",
            joint_names=[".*_(knuckle|finger)_.*"],
            open_command_expr={".*_(knuckle|finger)_.*": 0.04},
            close_command_expr={".*_(knuckle|finger)_.*": 0.00},
        )

        # Wheelchair + person asset
        self.scene.wheelchair_person = WHEELCHAIR_PERSON_CFG

        # Set the body name for the end effector
        self.commands.object_pose.body_name = "wrist_3_link"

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
