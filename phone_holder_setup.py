"""
Shared start-up code for the Mobile Phone Holder scripts.

By default a script connects to a scene that is open in the Unity Editor.
With --player it starts RCareWorld's prebuilt Linux player instead and builds
a simplified version of the scene in code, so no Unity project is needed.
"""

import argparse
import glob
import os
import re
import tempfile

import numpy as np
import pyrcareworld.attributes as attr
from pyrcareworld.demo import executable_path, urdf_path
from pyrcareworld.envs.base_env import RCareWorld

DEFAULT_PLAYER = os.path.join(executable_path, "Player", "Player.x86_64")

# All target positions are measured from the reference object.
REFERENCE_ID = 1
REFERENCE_POSITION = [0.195, 0.656, -0.463]
PHONE_ID = 2

# IDs and base positions match the Unity scenes. "tip" is the link that carries
# the phone, "phone" and "mount" are (position, size) in that link's frame.
ROBOTS = {
    "ur5": {
        "id": 184297,
        "position": [-0.096, 0.163, 0.0],
        "tip": "ee_link",
        "phone": ([0.0, 0.0, 0.054], [0.075, 0.150, 0.008]),
        "mount": ([0.0, 0.0, 0.025], [0.03, 0.03, 0.05]),
    },
    "kinova": {
        "id": 221584,
        "position": [-0.185, -0.003, 0.145],
        "tip": "GraspPoint_Link",
        "phone": ([0.0, 0.004, 0.0], [0.150, 0.008, 0.075]),
        "mount": ([0.0, -0.075, 0.0], [0.03, 0.15, 0.03]),
    },
    "franka": {
        "id": 639787,
        "position": [-0.043, 0.0, 0.0],
        "tip": None,  # attached to the gripper itself
        "phone": ([0.0, 0.109, 0.0], [0.150, 0.008, 0.075]),
    },
}


def start_env(robot_name):
    """Connect to the Unity Editor, or start the player with --player."""
    parser = argparse.ArgumentParser(
        description="Move a robot arm through five phone viewing positions."
    )
    parser.add_argument(
        "--player",
        nargs="?",
        const=DEFAULT_PLAYER,
        metavar="PATH",
        help="run in RCareWorld's prebuilt player instead of the Unity Editor "
        "(default PATH: the player inside your RCareWorld clone)",
    )
    args = parser.parse_args()

    if not args.player:
        return RCareWorld(assets=[], executable_file="@editor")

    env = RCareWorld(assets=[], executable_file=os.path.abspath(args.player))
    _build_scene(env, robot_name)
    return env


def close_gripper(env, gripper_id):
    """Close the gripper on the phone.

    The player's UR5 and Kinova have a fixed phone mount instead of a gripper,
    so there is nothing to close on those.
    """
    gripper = env.GetAttr(gripper_id)
    if isinstance(gripper, attr.ControllerAttr):
        gripper.GripperClose()
    env.step(50)


def _build_scene(env, robot_name):
    robot = ROBOTS[robot_name]
    robot_id = robot["id"]
    gripper_id = robot_id * 10  # RCareWorld's numbering for a robot's gripper

    if robot_name == "franka":
        arm = env.InstanceObject("franka_panda", robot_id, attr.ControllerAttr)
    elif robot_name == "kinova":
        path = os.path.join(urdf_path, "kinova_gen3", "GEN3_URDF_V12.urdf")
        arm = env.LoadURDF(path, robot_id, native_ik=True)
    else:
        arm = _load_ur5(env, robot_id)
    arm.SetTransform(position=robot["position"])

    _add_box(env, REFERENCE_ID, REFERENCE_POSITION, [0.02] * 3)
    env.step()

    parent = gripper_id if robot["tip"] is None else robot_id
    if "mount" in robot:
        mount = _add_box(env, gripper_id, *robot["mount"])
        _attach(mount, parent, robot["tip"], *robot["mount"])
    phone = _add_box(env, PHONE_ID, *robot["phone"])
    _attach(phone, parent, robot["tip"], *robot["phone"])

    env.SetViewTransform(position=[1.0, 1.1, -1.5])
    env.ViewLookAt([-0.13, 0.5, -0.28])
    env.step(20)


def _load_ur5(env, robot_id):
    """Load the UR5 with meshes that the player can display.

    The player cannot load the URDF's .dae visuals, so this shows the .stl
    collision meshes instead. Those have no surface normals, which would make
    the arm render black, so normals are added to temporary copies.
    """
    source = os.path.join(urdf_path, "UR5")
    with open(os.path.join(source, "ur5_robot.urdf")) as f:
        urdf = f.read()
    urdf = re.sub(r"meshes/ur5/\w+/(\w+)\.(dae|stl)", r"\1.stl", urdf)

    with tempfile.TemporaryDirectory() as tmp:
        meshes = os.path.join(source, "meshes", "ur5", "collision", "*.stl")
        for path in glob.glob(meshes):
            _copy_stl_with_normals(
                path, os.path.join(tmp, os.path.basename(path))
            )
        path = os.path.join(tmp, "ur5_robot.urdf")
        with open(path, "w") as f:
            f.write(urdf)
        arm = env.LoadURDF(path, robot_id, native_ik=True)
        env.step()  # Unity reads the files during this step
    return arm


def _copy_stl_with_normals(source, destination):
    triangle = np.dtype(
        [("normal", "<f4", 3), ("corners", "<f4", (3, 3)), ("extra", "<u2")]
    )
    with open(source, "rb") as f:
        header = f.read(84)
        triangles = np.frombuffer(f.read(), dtype=triangle).copy()
    corners = triangles["corners"]
    normals = np.cross(
        corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0]
    )
    length = np.linalg.norm(normals, axis=1, keepdims=True)
    triangles["normal"] = normals / np.maximum(length, 1e-12)
    with open(destination, "wb") as f:
        f.write(header + triangles.tobytes())


def _add_box(env, box_id, position, size):
    box = env.InstanceObject("Collider_Box", box_id, attr.ColliderAttr)
    box.EnabledAllCollider(False)  # visual only
    box.SetTransform(position=position, scale=size)
    return box


def _attach(box, parent_id, link, position, size):
    box.SetParent(parent_id, link or "")
    box.SetTransform(
        position=position, rotation=[0, 0, 0], scale=size, is_world=False
    )
