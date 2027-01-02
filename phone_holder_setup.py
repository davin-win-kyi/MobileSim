"""
Shared start-up and reporting code for the Mobile Phone Holder scripts.

By default a script connects to a scene that is open in the Unity Editor.
With --player it needs no Unity project: it starts RCareWorld's prebuilt
Dressing simulator and turns its scene into the phone holder scene.
"""

import argparse
import hashlib
import json
import shutil
import struct
import sys
import tempfile
from pathlib import Path

import numpy as np
import pyrcareworld
import pyrcareworld.attributes as attr
from pyrcareworld.envs.base_env import RCareWorld

HERE = Path(__file__).resolve().parent
SIMULATOR = Path(pyrcareworld.__file__).parents[2] / "template" / "Dressing"

# IDs and positions match the Unity scenes. "reach" is the distance in metres
# from the gripper's base to the point between its fingertips. "turn" is 180 if
# the phone is mounted the other way up. "view" is where the camera of the
# --player window stands and the point it looks at.
ROBOTS = {
    "ur5": {
        "model": "ur5_robotiq85",
        "id": 184297,
        "position": [-0.096, 0.163, 0.0],
        "reach": 0.15,
        "turn": 0,
        "view": [[0.6, 0.9, -1.9], [-0.45, 0.2, -0.4]],
    },
    "kinova": {
        "model": "kinova_gen3_robotiq85",
        "id": 221584,
        "position": [-0.185, -0.003, 0.145],
        "reach": 0.15,
        "turn": 0,
        "view": [[0.9, 0.95, -1.6], [-0.8, 0.15, -0.4]],
    },
    "franka": {
        "model": "franka_panda",
        "id": 639787,
        "position": [0.051, 0.0, 0.217],
        "reach": 0.105,
        "turn": 180,
        "view": [[0.9, 0.9, -1.9], [0.0, 0.25, -0.35]],
    },
}

# All target positions are measured from the reference object.
REFERENCE_ID = 1
REFERENCE_POSITION = [0.195, 0.656, -0.463]


def start_env(robot_name):
    """Connect to the Unity Editor, or start the simulator with --player."""
    parser = argparse.ArgumentParser(
        description="Move a robot arm through five phone viewing positions."
    )
    parser.add_argument(
        "--player",
        action="store_true",
        help="run in RCareWorld's prebuilt simulator instead of Unity",
    )
    if not parser.parse_args().player:
        return PhoneHolderEnv(robot_name, "@editor")

    folder = tempfile.TemporaryDirectory(prefix="mobilesim_")
    env = PhoneHolderEnv(robot_name, _prepare_simulator(robot_name, folder))
    env.folder = folder  # keeps the folder until the simulator has closed
    _add_robot(env, ROBOTS[robot_name])
    return env


class PhoneHolderEnv(RCareWorld):
    """RCareWorld that also reports where the arm stops and how long it took."""

    def __init__(self, robot_name, executable_file):
        self.robot = ROBOTS[robot_name]
        self.time = 0.0  # simulated seconds
        self.start = self.target = None  # of the current move
        self.path = []  # (seconds, gripper, phone) since the move started
        super().__init__(assets=[], executable_file=executable_file)

    def report(self, name):
        """Hold for two seconds, then print where the arm is and when."""
        self.step(100)
        times, gripper, phone = (np.array(column) for column in zip(*self.path))
        last = times > times[-1] - 1
        rest = phone[last].mean(axis=0)
        away = np.linalg.norm(phone - rest, axis=1)
        sway = away[last].max()
        result = {
            "name": name,
            "phone": rest,
            # Arrived means it stays within 1 cm, or within its sway.
            "seconds": times[away > max(sway, 0.01)].max(initial=0),
            "gap": np.linalg.norm(gripper - self.target, axis=1)[last].mean(),
            "sway": sway,
            "joints": np.ravel(self.attrs[self.robot["id"]].data["joint_positions"]),
        }
        print(
            "{name}: phone at x {phone[0]:.2f}, y {phone[1]:.2f}, "
            "z {phone[2]:.2f} m after {seconds:.1f} s, "
            "gripper {gap:.2f} m from its target".format(**result)
            + (f", swaying by {sway:.2f} m" if sway > 0.015 else "")
            + "\n    joint angles in degrees: "
            + ", ".join(f"{angle:.1f}" for angle in result["joints"])
        )
        self.start, self.path = None, []
        return result

    def _send_instance_data(self, object_id, message, *args):
        if object_id == self.robot["id"] and message.startswith("IKTargetDo"):
            if self.start is None:
                self.start = self.time
            if message == "IKTargetDoMove":
                self.target = np.array(args[0])
        super()._send_instance_data(object_id, message, *args)

    def _step(self, count=1, simulate=True, collect=True):
        try:
            for _ in range(max(count, 1)):
                super()._step(1, simulate, collect)
                self._track()
        except KeyboardInterrupt:
            sys.exit()  # Ctrl+C is the normal way to quit

    def _track(self):
        self.time += self.data.get("fixed_delta_time", 0.02)
        if self.start is not None:
            # The scripts steer the gripper's base, which carries the phone.
            gripper = self.attrs[self.robot["id"] * 10].data
            matrix = np.reshape(gripper["local_to_world_matrix"], (4, 4))
            phone = matrix @ [0, self.robot["reach"], 0, 1]
            seconds = self.time - self.start
            self.path.append((seconds, matrix[:3, 3], phone[:3]))


def _prepare_simulator(robot_name, folder):
    """Copy the Dressing simulator with its scene changed to ours.

    Only the scene layout is rewritten: the table, coat rack and gown are
    switched off and the person is seated next to the arm. The large files
    are linked, so nothing in the RCareWorld folder changes.
    """
    edits = json.loads((HERE / "scene_edits.json").read_text())
    source = SIMULATOR / "DressingPlayer_Data"
    try:
        scene = bytearray((source / "level0").read_bytes())
    except FileNotFoundError:
        sys.exit(f"RCareWorld's simulator is missing from {SIMULATOR}.")
    if hashlib.sha256(scene).hexdigest() != edits["level0_sha256"]:
        sys.exit(f"{source / 'level0'} is not the version MobileSim expects.")

    for position in edits["hide"].values():
        scene[position] = 0
    moves = [edits["wheelchair"][robot_name], edits["floor"]]
    for position, values in moves + list(edits["pose"].values()):
        struct.pack_into("<7f", scene, position, *values)

    copy = Path(folder.name)
    data = copy / source.name
    data.mkdir()
    for path in source.iterdir():
        if path.name != "level0":
            (data / path.name).symlink_to(path)
    (data / "level0").write_bytes(scene)
    (copy / "UnityPlayer.so").symlink_to(SIMULATOR / "UnityPlayer.so")
    return shutil.copy(SIMULATOR / "DressingPlayer.x86_64", copy)


def _add_robot(env, robot):
    env.GetAttr(315893).Destroy()  # the Dressing scene's own arm

    arm = env.InstanceObject(robot["model"], robot["id"], attr.ControllerAttr)
    arm.SetTransform(position=robot["position"])
    if robot["model"].startswith("kinova"):
        # This Kinova steers its fingertips. Steer the gripper's base instead,
        # like the other arms and the Unity scene.
        arm.SetIKTargetOffset(position=[0, -robot["reach"], 0])
        # With its standard damping of 9000, it stops up to 3 cm from the target.
        arm.SetJointDamping([3000] * 7)
    reference = env.InstanceObject("Empty", REFERENCE_ID)
    reference.SetTransform(position=REFERENCE_POSITION)

    phone = env.InstanceObject("GameObject_Box", 2, attr.GameObjectAttr)
    phone.SetColor([0.05, 0.05, 0.06, 1])
    screen = env.InstanceObject("GameObject_Quad", 3, attr.GameObjectAttr)
    screen.SetTexture(str(HERE / "images" / "screen_portrait.png"))
    env.step()

    # The phone sits across the fingertips and faces away from the gripper.
    for part, distance, size in (
        (phone, robot["reach"] + 0.012, [0.075, 0.008, 0.150]),
        (screen, robot["reach"] + 0.0165, [0.069, 1, 0.144]),
    ):
        part.SetParent(robot["id"] * 10)
        part.SetTransform(
            [0, distance, 0], [0, robot["turn"], 0], size, is_world=False
        )

    camera, focus = robot["view"]
    env.SetViewTransform(position=camera)
    env.ViewLookAt(focus)
    env.step(20)
