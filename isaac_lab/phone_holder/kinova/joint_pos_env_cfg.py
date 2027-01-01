# Copyright (c) 2022-2025, The Isaac Lab Project Developers.
# All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

from isaaclab.envs import mdp
from isaaclab.markers.config import FRAME_MARKER_CFG
from isaaclab.sensors import FrameTransformerCfg
from isaaclab.sensors.frame_transformer.frame_transformer_cfg import OffsetCfg
from isaaclab.utils import configclass

from ..assets import KINOVA_GEN3_ROBOTIQ85_PHONE_HOLDER_CFG, WHEELCHAIR_PERSON_CFG
from .kinova_phoneholder_env_cfg import KinovaPhoneHolderTemplateEnvCfg


@configclass
class KinovaPhoneHolderEnvCfg(KinovaPhoneHolderTemplateEnvCfg):
    def __post_init__(self):
        # post init of parent
        super().__post_init__()

        # Set Kinova as the robot
        self.scene.robot = KINOVA_GEN3_ROBOTIQ85_PHONE_HOLDER_CFG.replace(prim_path="{ENV_REGEX_NS}/Robot")

        # Kinova Arm Actions
        self.actions.arm_action = mdp.JointPositionActionCfg(
            asset_name="robot", joint_names=["joint_[1-7]"], scale=0.5, use_default_offset=True
        )

        # Kinova Gripper Actions
        self.actions.gripper_action = mdp.BinaryJointPositionActionCfg(
            asset_name="robot",
            joint_names=[".*_(knuckle|finger)_.*"],
            open_command_expr={".*_(knuckle|finger)_.*": 0.04},
            close_command_expr={".*_(knuckle|finger)_.*": 0.00},
        )

        # Set the body name for the end effector
        self.commands.object_pose.body_name = "end_effector_link"

        # Wheelchair + person scene asset
        self.scene.wheelchair_person = WHEELCHAIR_PERSON_CFG

        # Listens to the required transforms
        marker_cfg = FRAME_MARKER_CFG.copy()
        marker_cfg.markers["frame"].scale = (0.1, 0.1, 0.1)
        marker_cfg.prim_path = "/Visuals/FrameTransformer"
        self.scene.ee_frame = FrameTransformerCfg(
            prim_path="{ENV_REGEX_NS}/Robot/gen3n7_instanceable/base_link",
            debug_vis=False,
            visualizer_cfg=marker_cfg,
            target_frames=[
                FrameTransformerCfg.FrameCfg(
                    prim_path="{ENV_REGEX_NS}/Robot/gen3n7_instanceable/end_effector_link",
                    name="end_effector",
                    offset=OffsetCfg(
                        pos=[0.0, 0.0, 0.1034],
                    ),
                ),
            ],
        )
