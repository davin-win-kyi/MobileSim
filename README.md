# MobileSim

**MobileSim was made for users with mobility impairments.** It simulates a robot arm that holds a phone for a person in a power wheelchair and moves it between five viewing positions, so they do not have to hold the phone or reach for it.

There is one script each for the UR5, Kinova Gen3, and Franka Panda arms, in two versions:

- **RCareWorld version:** built on [RCareWorld](https://github.com/empriselab/RCareWorld). The sections from [Positions](#positions) to [Using your own Unity scene](#using-your-own-unity-scene) are about this version.
- **Isaac Lab version:** built on NVIDIA's [Isaac Lab](https://github.com/isaac-sim/IsaacLab) and Isaac Sim. Its videos and instructions are under [Isaac Lab version](#isaac-lab-version).

There are also [recordings from MuJoCo](#mujoco-recordings), another robot simulator.

![A woman in a power wheelchair with a robot arm holding a phone in front of her, shown for three arms in five positions each](images/positions.jpg)

The person in the scene is one of RCareWorld's avatars, a woman with a C4-C5 spinal cord injury.

## Positions

Each script moves the phone through the same five positions in order:

1. **Unlock:** in front of the user
2. **Reading above:** raised
3. **Reading below:** lowered
4. **Reading from the left**
5. **Reading from the right**

Left and right are as seen when facing the person. The phone stays about 50 cm from the person's eyes, with the screen facing them. From unlock, it moves about 20 cm up, down, and to each side.

The tables below show where the phone stops, how long it takes to get there, and how far the arm stops from the position the script asks for. [How to read the numbers](#how-to-read-the-numbers) explains each column.

### UR5

![The UR5 moving the phone through the five positions in front of the person](images/ur5.gif)

| Position | Phone position x, y, z (m) | Time (s) | Distance from target (cm) |
| --- | --- | --- | --- |
| Unlock | -0.50, 0.63, -0.61 | 4.1 | 0.3 |
| Reading above | -0.51, 0.82, -0.61 | 2.0 | 0.6 |
| Reading below | -0.48, 0.43, -0.61 | 2.1 | 0.2 |
| Reading from the left | -0.50, 0.63, -0.81 | 2.0 | 0.5 |
| Reading from the right | -0.49, 0.63, -0.41 | 2.1 | 0.2 |

[Download the UR5 video (MP4)](videos/ur5.mp4?raw=true)

### Kinova Gen3

![The Kinova Gen3 moving the phone through the five positions in front of the person](images/kinova.gif)

| Position | Phone position x, y, z (m) | Time (s) | Distance from target (cm) |
| --- | --- | --- | --- |
| Unlock | -0.30, 0.63, -0.47 | 4.2 | 0.3 |
| Reading above | -0.30, 0.82, -0.48 | 2.0 | 1.6 |
| Reading below | -0.28, 0.43, -0.47 | 2.1 | 0.4 |
| Reading from the left | -0.29, 0.61, -0.68 | 2.1 | 2.7 |
| Reading from the right | -0.30, 0.63, -0.26 | 2.1 | 0.3 |

[Download the Kinova video (MP4)](videos/kinova.mp4?raw=true)

### Franka Panda

![The Franka Panda moving the phone through the five positions in front of the person](images/franka.gif)

| Position | Phone position x, y, z (m) | Time (s) | Distance from target (cm) |
| --- | --- | --- | --- |
| Unlock | 0.09, 0.57, -0.46 | 5.1 | 0.0 |
| Reading above | 0.09, 0.78, -0.46 | 2.0 | 0.0 |
| Reading below | 0.10, 0.37, -0.46 | 2.1 | 0.0 |
| Reading from the left | 0.10, 0.57, -0.67 | 2.0 | 0.0 |
| Reading from the right | 0.10, 0.57, -0.26 | 2.1 | 0.0 |

[Download the Franka video (MP4)](videos/franka.mp4?raw=true)

### How to read the numbers

- **Phone position** is in metres. From the person's point of view, x points forward, y points up, and z points to their left. The scripts measure every target from a reference point at (0.195, 0.656, -0.463).
- **Time** runs from the start of the move until the phone stays within 1 cm of where it stops. The scripts give each move 2 seconds. Unlock takes longer because the arm first spends 2 to 3 seconds getting into position.
- **Distance from target** is measured from the arm's gripper to the position the script asks for. All three arms reach all five positions.
- **A slow computer** gives the same results, but the movements take longer than the times in the tables.
- All numbers and videos come from the simulator, not from a real robot. The arm's mount is not shown.

## Quick start

You need Linux with a desktop display, [Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/install/index.html), and about 2.5 GB of free disk space. You do not need Unity. These steps were tested on Ubuntu 22.04 with Python 3.10.

1. Install the system packages:

   ```bash
   sudo apt-get update
   sudo apt-get install git libminizip1
   ```

2. Download RCareWorld, which includes the simulator. The `phy-robo-care` branch is required.

   ```bash
   GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 -b phy-robo-care https://github.com/empriselab/RCareWorld.git
   ```

   You can ignore the message `Encountered 1 file(s) that should have been pointers` if it appears.

3. Install its Python package. Keep the `-e`, because MobileSim uses it to find the simulator.

   ```bash
   conda create -y -n rcareworld python=3.10
   conda activate rcareworld
   pip install -e ./RCareWorld/pyrcareworld
   ```

4. Download MobileSim and run a script:

   ```bash
   git clone https://github.com/davin-win-kyi/mobilesim.git
   cd mobilesim
   python Mobile_Phone_Holder_UR5.py --player
   ```

A window opens and the arm moves through the five positions in about 25 seconds, holding for 2 seconds at each one. The terminal prints the phone's position and time at every stop. The window then stays open. Press `Ctrl+C` in the terminal to quit.

You can ignore the red `DllNotFoundException` in the window. It comes from an RCareWorld feature that MobileSim does not use.

## Files

| File | Contents |
| --- | --- |
| `Mobile_Phone_Holder_UR5.py` | The five positions for the UR5 |
| `Mobile_Phone_Holder_Kinova.py` | The five positions for the Kinova Gen3 |
| `Mobile_Phone_Holder_Franka.py` | The five positions for the Franka Panda |
| `phone_holder_setup.py` | Start-up and measuring code that the three scripts share |
| `scene_edits.json` | Changes that turn RCareWorld's Dressing scene into this one |

## Customizing

- **Positions:** change the offsets added to `default_position`. They are in metres.
- **Phone angle:** change `rotation` in the `IKTargetDoRotate` calls. It is in degrees and turns the last link of the arm. The gripper is mounted on that link at 90 degrees on the UR5 and at 45 degrees on the Franka.
- **Speed:** change `duration`, the length of each move in seconds.
- **Start:** each script first puts the arm where it can reach all five positions, and then sets which way its elbow bends. Keep these steps if you only want to change the positions. The Kinova's starting pose is for the simulator only: it bends the wrist (joint 6) to about 127 degrees, and a real Gen3 [stops at about 120](https://github.com/Kinovarobotics/ros2_kortex/blob/main/kortex_description/arms/gen3/7dof/urdf/gen3_macro.xacro).

## Using your own Unity scene

Without `--player`, a script connects to a scene that is open in the Unity Editor. This needs a Unity project with the RCareWorld assets, which is not included here. The scene must contain a reference object with ID `1`, which all positions are measured from, and a robot with these IDs:

| Robot | Robot ID | Gripper ID | New arm position x, y, z (m) |
| --- | --- | --- | --- |
| UR5 | `184297` | `1842970` | 0.0, 0.163, -0.45 |
| Kinova Gen3 | `221584` | `2215840` | -0.185, -0.003, -0.205 |
| Franka Panda | `639787` | `6397870` | 0.45, 0.0, -0.05, turned by 180 degrees |

Each script also moves the arm, with everything attached to it, to the new position in the table. These positions fit a reference object at (0.195, 0.656, -0.463).

1. Open the scene in the Unity Editor.
2. Run the script without any options, for example `python Mobile_Phone_Holder_UR5.py`.
3. When the terminal prints `Waiting for UnityEditor play...`, press **Play** in Unity.

## Isaac Lab version

This version does the same thing in [Isaac Lab](https://github.com/isaac-sim/IsaacLab), NVIDIA's framework for robot simulation and learning, which runs on Isaac Sim. It has its own scripts in the [isaac_lab](isaac_lab) folder and does not need RCareWorld.

![A woman in a power wheelchair looking at a phone held by a robot arm, shown for three arms in five positions each](images/isaac_lab_positions.jpg)

- **Scene:** a robot arm that holds a phone, next to a person in a power wheelchair. Each arm has its own Isaac Lab task.
- **Order:** a state machine written in [NVIDIA Warp](https://github.com/NVIDIA/warp) moves the phone to unlock, above, below, right, and left. Left and right are the person's own. Each stop takes 3 seconds including the move, or 5 seconds for above, and the arm only moves on if the gripper is within 5 cm of its target.
- **Movement:** inverse kinematics turns the position and angle of each target into joint movements.
- **Targets:** they were found by driving each arm with the keyboard, which you can also do to [find new ones](#find-new-positions).

### UR5 in Isaac Lab

![The UR5 in Isaac Lab moving the phone through the five positions in front of the person](images/isaac_lab_ur5.gif)

[Download the UR5 video (MP4)](videos/isaac_lab_ur5.mp4?raw=true)

### Kinova Gen3 in Isaac Lab

![The Kinova Gen3 in Isaac Lab moving the phone through the five positions in front of the person](images/isaac_lab_kinova.gif)

[Download the Kinova video (MP4)](videos/isaac_lab_kinova.mp4?raw=true)

### Franka Panda in Isaac Lab

![The Franka Panda in Isaac Lab moving the phone through the five positions in front of the person](images/isaac_lab_franka.gif)

[Download the Franka video (MP4)](videos/isaac_lab_franka.mp4?raw=true)

### How close the arms get

All three arms reach all five positions. The table shows the distance between the gripper and its target, in centimetres, at the moment the arm moves on.

| Position | UR5 | Kinova Gen3 | Franka Panda |
| --- | --- | --- | --- |
| Unlock | 3.0 | 3.7 | 0.4 |
| Reading above | 0.5 | 0.5 | 0.4 |
| Reading below | 2.2 | 1.8 | 0.4 |
| Reading from the right | 1.6 | 1.7 | 0.4 |
| Reading from the left | 2.6 | 2.9 | 0.4 |

- **The UR5 and the Kinova are still moving** when their time is up, because they slow down as they get close. They get closest at above, where they have the most time.
- **The Franka stops exactly on its targets.** Its 0.4 cm is the distance between the point that is steered and the point that is measured.
- **The Kinova bends its wrist (joint 6) to about 123 degrees** at above, right, and left, but a real Gen3 [stops at about 120](https://github.com/Kinovarobotics/ros2_kortex/blob/main/kortex_description/arms/gen3/7dof/urdf/gen3_macro.xacro). With the real limit switched on, the simulated arm still got within 4 cm of all five targets.
- As above, all numbers and videos come from the simulator, and the arm's mount is not shown.

### Run the Isaac Lab version

You need Linux, an NVIDIA RTX graphics card, and an internet connection, because the robot models load from NVIDIA's server. The scripts were tested on Ubuntu 22.04 with Isaac Sim 4.5, Isaac Lab 2.1, and an RTX 3080.

1. Install Isaac Sim 4.5 and Isaac Lab 2.1 with the [installation guide](https://isaac-sim.github.io/IsaacLab/v2.1.0/source/setup/installation/index.html), and activate the Conda environment that you set up there.

2. Download MobileSim and run a script:

   ```bash
   git clone https://github.com/davin-win-kyi/mobilesim.git
   cd mobilesim
   python isaac_lab/mobile_phone_holder_UR5.py
   ```

   The other two are `mobile_phone_holder_kinova.py` and `mobile_phone_holder_franka.py`.

A window opens, the arm moves through the five positions in 17 seconds, and the window closes again. The terminal prints the gripper's position and its distance from the target at every stop. The first start can take several minutes. To run without a window, add `--headless`.

**The person is not included.** The woman in the videos is a 3D scan, [091_Aya by Atelier Brown](https://3d3d3d.gumroad.com/l/free_091), whose license does not allow sharing the file. Without it, you see only the arm and the phone, and the arm moves in the same way. To add a person, save a USD model that has a rigid body as `isaac_lab/assets/wheelchair_person.usd`, and set its position and size in `isaac_lab/phone_holder/assets.py`.

### Find new positions

1. Drive an arm with the keyboard. `--arm` can be `UR5`, `Kinova`, or `Franka`.

   ```bash
   python isaac_lab/teleop.py --arm UR5
   ```

2. Click the window and move the arm. The terminal lists the keys.
3. Press `P` to print where the gripper is, for example `pose(0.3470, 0.3174, 0.4373, -0.0155, -0.0014, 0.7006, 0.7133)`.
4. In the arm's script, replace the `pose(...)` of one of the five positions with the one you printed.

The first three numbers are the distance from the arm's base in metres: x to the person's right, y in the direction they face, and z up. The other four are the angle, as a quaternion (w, x, y, z).

To change how long the phone stays at each position, edit the `WaitTime` numbers near the top of the script. A run ends after 17 seconds; `episode_length_s` in `isaac_lab/phone_holder/<arm>/<arm>_phoneholder_env_cfg.py` changes that.

### Isaac Lab files

| File or folder | Contents |
| --- | --- |
| `isaac_lab/mobile_phone_holder_*.py` | The five positions and the state machine, one script for each arm |
| `isaac_lab/teleop.py` | Keyboard control for finding new positions |
| `isaac_lab/phone_holder/` | The Isaac Lab tasks: scene, robots, and control settings |
| `isaac_lab/assets/` | The phone, and a file for each arm that puts the phone in its gripper |

## MuJoCo recordings

These recordings show the five positions in [MuJoCo](https://mujoco.org/), another robot simulator. Only the recordings are here, not the code.

- **Distance:** the wheelchair is placed so that the phone is 40 cm from the person's eyes at the first position.
- **Targets:** the Kinova's are the same as in the RCareWorld version. The UR5e and Franka recordings still show that version's earlier targets, from before the two arms were placed in front of the person.
- **Reach:** the UR5e and the Kinova reach all five of their targets to within 1 cm. The Franka reaches only the one for reading below. Its other four are too far away, so there it stops as close as it can.
- **Arms:** the first arm is a UR5e, the newer version of the UR5. The pole under each arm only stands in for a mount.
- **3D models:** the robots are from [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie). The person is [091_Aya](https://3d3d3d.gumroad.com/l/free_091) by Atelier Brown.

### UR5e in MuJoCo

![The UR5e in MuJoCo moving the phone through the five positions in front of the person](images/mujoco_ur5.gif)

[Download the UR5e video (MP4)](videos/mujoco_ur5.mp4?raw=true)

### Kinova Gen3 in MuJoCo

![The Kinova Gen3 in MuJoCo moving the phone through the five positions in front of the person](images/mujoco_kinova.gif)

[Download the Kinova video (MP4)](videos/mujoco_kinova.mp4?raw=true)

### Franka Panda in MuJoCo

![The Franka Panda in MuJoCo moving the phone through the five positions in front of the person](images/mujoco_franka.gif)

[Download the Franka video (MP4)](videos/mujoco_franka.mp4?raw=true)

## License

Apache License 2.0; see [LICENSE](LICENSE). RCareWorld is developed by the EmPRISE Lab; see [NOTICE](NOTICE) for attribution.

The `isaac_lab` folder is based on Isaac Lab and uses its BSD 3-Clause License; see [isaac_lab/LICENSE](isaac_lab/LICENSE). The robot models belong to their makers and are not part of this repository.
