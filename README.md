# MobileSim

**MobileSim was made for users with mobility impairments.** It simulates a robot arm that holds a phone for a person in a power wheelchair and moves it between five viewing positions, so they do not have to hold the phone or reach for it.

![A woman in a power wheelchair with a robot arm holding a phone in front of her, shown for three arms in five positions each](images/positions.jpg)

The person in the scene is one of RCareWorld's avatars, a woman with a C4-C5 spinal cord injury.

## Goal

MobileSim is a first step toward a phone holder on a real robot arm. It has two goals:

- **Prepare for the real world.** Simulate the phone holder with different robot arms, and collect the positions, joint angles, and other numbers that help to choose an arm and set it up. So far, all three arms can do the task, but a real Kinova would need slower moves. See [Moving to a real arm](#moving-to-a-real-arm).
- **Benchmark the simulators.** Run the same task in RCareWorld, Isaac Lab, and MuJoCo, and compare how each one performs. So far, RCareWorld is best for seeing the person and the arm together, Isaac Lab for testing many arms at once, and MuJoCo is the fastest with one arm. See [Comparing the simulators](#comparing-the-simulators).

All results come from simulation. Nothing has been tested on a real arm yet.

## What is included

There is one script each for the UR5, Kinova Gen3, and Franka Panda arms, in two versions:

- **RCareWorld version:** built on [RCareWorld](https://github.com/empriselab/RCareWorld). The sections from [Positions](#positions) to [Using your own Unity scene](#using-your-own-unity-scene) are about this version.
- **Isaac Lab version:** built on NVIDIA's [Isaac Lab](https://github.com/isaac-sim/IsaacLab) and Isaac Sim. Its videos and instructions are under [Isaac Lab version](#isaac-lab-version).

There are also [recordings from MuJoCo](#mujoco-recordings), another robot simulator.

[measurements.csv](measurements.csv) has the numbers of all three simulators in one file.

## Positions

Each script moves the phone through the same five positions in order:

1. **Unlock:** in front of the user
2. **Reading above:** raised
3. **Reading below:** lowered
4. **Reading from the left**
5. **Reading from the right**

Left and right are as seen when facing the person. The phone stays upright and about 50 cm from the person's eyes, with the screen facing them. From unlock, it moves about 20 cm up, down, and to each side.

The tables below show where the phone stops, how long it takes to get there, how far the arm stops from the position the script asks for, and the angles of its joints. [How to read the numbers](#how-to-read-the-numbers) explains each column.

### UR5

![The UR5 moving the phone through the five positions in front of the person](images/ur5.gif)

| Position | Phone position x, y, z (m) | Time (s) | Distance from target (cm) | Joint angles 1 to 6 (degrees) |
| --- | --- | --- | --- | --- |
| Unlock | -0.50, 0.63, -0.61 | 4.2 | 0.3 | 100.7, -104.6, 101.8, -7.0, 100.6, -1.9 |
| Reading above | -0.51, 0.82, -0.61 | 2.0 | 0.6 | 100.7, -82.6, 35.7, 57.8, 100.5, 1.9 |
| Reading below | -0.48, 0.43, -0.61 | 2.1 | 0.2 | 100.4, -91.7, 137.6, -76.0, 98.9, -5.2 |
| Reading from the left | -0.49, 0.63, -0.81 | 2.0 | 0.4 | 135.6, -78.8, 77.9, -21.9, 153.7, -21.0 |
| Reading from the right | -0.49, 0.63, -0.41 | 2.1 | 0.2 | 46.4, -109.8, 106.0, -17.5, 28.1, 19.2 |

[Download the UR5 video (MP4)](videos/ur5.mp4?raw=true)

### Kinova Gen3

![The Kinova Gen3 moving the phone through the five positions in front of the person](images/kinova.gif)

| Position | Phone position x, y, z (m) | Time (s) | Distance from target (cm) | Joint angles 1 to 7 (degrees) |
| --- | --- | --- | --- | --- |
| Unlock | -0.30, 0.63, -0.46 | 4.1 | 0.1 | 81.8, 48.4, -64.4, -110.2, -123.5, 65.8, 90.4 |
| Reading above | -0.30, 0.83, -0.47 | 1.9 | 0.5 | 98.2, 25.5, -74.0, -45.1, -132.7, 98.6, 136.0 |
| Reading below | -0.28, 0.43, -0.46 | 2.0 | 0.1 | 96.9, 82.8, -96.0, -134.2, -131.3, 54.4, 50.4 |
| Reading from the left | -0.29, 0.62, -0.67 | 2.0 | 0.9 | 135.7, 58.2, -95.9, -53.5, -139.1, 95.4, 106.3 |
| Reading from the right | -0.29, 0.63, -0.26 | 2.0 | 0.1 | 23.4, 63.9, -30.2, -126.2, -115.9, 70.1, 109.5 |

[Download the Kinova video (MP4)](videos/kinova.mp4?raw=true)

### Franka Panda

![The Franka Panda moving the phone through the five positions in front of the person](images/franka.gif)

| Position | Phone position x, y, z (m) | Time (s) | Distance from target (cm) | Joint angles 1 to 7 (degrees) |
| --- | --- | --- | --- | --- |
| Unlock | 0.09, 0.57, -0.46 | 5.1 | 0.0 | -15.2, -18.2, -6.7, -132.1, -110.2, 104.1, -16.8 |
| Reading above | 0.09, 0.78, -0.46 | 2.0 | 0.0 | -10.2, -16.8, -10.5, -98.2, -79.4, 108.8, -57.2 |
| Reading below | 0.10, 0.37, -0.46 | 2.1 | 0.0 | -14.5, 10.3, -3.9, -141.4, -119.1, 72.4, 16.8 |
| Reading from the left | 0.10, 0.57, -0.67 | 2.0 | 0.0 | -12.3, 30.0, 1.2, -73.6, -98.4, 78.9, -32.8 |
| Reading from the right | 0.10, 0.57, -0.26 | 2.1 | 0.0 | -28.5, -61.9, -24.2, -157.4, -138.9, 143.3, -18.1 |

[Download the Franka video (MP4)](videos/franka.mp4?raw=true)

### How to read the numbers

- **Phone position** is in metres. From the person's point of view, x points forward, y points up, and z points to their left. The scripts measure every target from a reference point at (0.195, 0.656, -0.463).
- **Time** runs from the start of the move until the phone stays within 1 cm of where it stops. The scripts give each move 2 seconds. Unlock takes longer because the arm first spends 2 to 3 seconds getting into position.
- **Distance from target** is measured from the arm's gripper to the position the script asks for. All three arms reach all five positions.
- **Joint angles** start with the joint closest to the arm's base. Their zero and direction are the same as in the makers' own robot descriptions (URDF files), so they can be used for a real arm. See [Moving to a real arm](#moving-to-a-real-arm) before you try.
- **Your joint angles can differ by a few degrees** on the Kinova and the Franka, because they have one joint more than they need. Now and then, the Kinova reaches the same pose with joints 1 and 7 turned by 180 degrees and joints 2, 4, and 6 bent the opposite way.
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

A window opens and the arm moves through the five positions in about 25 seconds, holding for 2 seconds at each one. The terminal prints the phone's position, the time, and the joint angles at every stop. The window then stays open. Press `Ctrl+C` in the terminal to quit.

You can ignore the red `DllNotFoundException` in the window. It comes from an RCareWorld feature that MobileSim does not use.

## Files

| File | Contents |
| --- | --- |
| `Mobile_Phone_Holder_UR5.py` | The five positions for the UR5 |
| `Mobile_Phone_Holder_Kinova.py` | The five positions for the Kinova Gen3 |
| `Mobile_Phone_Holder_Franka.py` | The five positions for the Franka Panda |
| `phone_holder_setup.py` | Start-up and measuring code that the three scripts share |
| `scene_edits.json` | Changes that turn RCareWorld's Dressing scene into this one |
| `measurements.csv` | The numbers of all three simulators, see [The measurements file](#the-measurements-file) |

## Customizing

- **Positions:** change the offsets added to `default_position`. They are in metres.
- **Phone angle:** change `rotation` in the `IKTargetDoRotate` calls. It is in degrees and turns the last link of the arm. The gripper is mounted on that link at 90 degrees on the UR5 and at 45 degrees on the Franka.
- **Speed:** change `duration`, the length of each move in seconds.
- **Start:** each script first puts the arm where it can reach all five positions, and then sets which way its elbow bends. Keep these steps if you only want to change the positions. The Kinova's starting pose is for the simulator only: it bends the wrist (joint 6) to about 128 degrees, and a real Gen3 [stops at about 120](https://github.com/Kinovarobotics/ros2_kortex/blob/main/kortex_description/arms/gen3/7dof/urdf/gen3_macro.xacro).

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

In the Unity Editor, the Kinova stops up to 3 cm from its targets, because its joints have a damping of 9000 there. `--player` lowers it to 3000, which brings the arm to within 1 cm.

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

These recordings show the five positions of the RCareWorld version in [MuJoCo](https://mujoco.org/), another robot simulator. Only the recordings are here, not the code.

- **Distance:** the wheelchair is placed so that the phone is 40 cm from the person's eyes at the first position.
- **Reach:** all three arms reach all five positions to within 1 cm.
- **Arms:** the first arm is a UR5e, the newer version of the UR5. As above, the arm's mount is not shown.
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

## Comparing the simulators

All three arms reach all five positions in all three simulators. The simulators differ in how close the arms get, how fast they run, and what they need:

| | RCareWorld | Isaac Lab | MuJoCo |
| --- | --- | --- | --- |
| Farthest from a target | UR5 0.6 cm<br>Kinova 0.9 cm<br>Franka 0.0 cm | UR5 0.1 cm<br>Kinova 0.2 cm<br>Franka 0.0 cm<br>with extra time (see below) | UR5e 0.2 cm<br>Kinova 0.1 cm<br>Franka 0.1 cm |
| Time for one move | 1.9 to 2.1 s | UR5 3.3 to 6.4 s<br>Kinova 3.4 to 4.7 s<br>Franka 0.4 to 0.9 s | 1.7 to 2.2 s |
| Simulation speed, one arm | Real time, or 3.7 times as fast with its clock sped up | 1.3 to 1.9 times real time | 22 to 23 times real time |
| Length of one simulation step | 0.02 s | 0.01 s | 0.002 s |
| Joint limits | Up to 10 degrees wider than the makers' | Up to 10 degrees wider for the Kinova | As the makers' |
| Joint speed | Not limited | Limited to the makers' | Limited to the makers' or less |
| Person in the scene | Included | Add your own 3D model | Add your own 3D model |
| Runs on | Linux with a display | Linux with an NVIDIA RTX graphics card | Linux, Windows, or macOS, without a graphics card |

- **Same targets:** RCareWorld and MuJoCo use the same targets and plan 2 seconds for each move. The first RCareWorld move takes 2 to 3 seconds longer, because the arm gets into position first.
- **Isaac Lab is different:** it has its own targets, and the arm stands beside the person. The target jumps to the next position, and the arm follows as fast as its settings allow. Its scripts move on after 3 to 5 seconds, when the UR5 and the Kinova can still be up to 4 cm away. The table shows runs with at least 8 seconds for each position.
- **Simulation speed** was measured without a window on a computer with an AMD Ryzen 5 5500 processor and an NVIDIA RTX 3080 graphics card.

### What the comparison shows

- **RCareWorld is best for seeing the person and the arm together.** It comes with avatars of people with disabilities, so you can check how close the arm gets and how the phone looks from the person's seat. It normally runs in real time. With `env.SetTimeScale(4)` after `start_env`, it is 3.7 times as fast, with the same results.
- **Isaac Lab is made for many tests at once.** With `--num_envs 1024`, it moved 1,024 UR5 arms at the same time and took only 1.4 times as long as with one.
- **MuJoCo is the fastest with one arm.** It is also the only one where every joint stays within the makers' limits for both angle and speed. Its code is not part of this repository, only the recordings.
- **The distances mostly depend on the control settings, not on the simulator.** In RCareWorld, for example, the Kinova stopped up to 2.7 cm from its targets until its joint damping was lowered from 9000 to 3000.
- **It is still open which simulator is closest to reality.** To find out, move a real arm to the same joint angles and measure where the phone ends up.

## Moving to a real arm

These numbers can help to choose an arm and to set it up. They come from the RCareWorld version, and the joint angles for each position are in the tables under [Positions](#positions).

| | UR5 | Kinova Gen3 | Franka Panda |
| --- | --- | --- | --- |
| Weight | 18.4 kg | 8.2 kg | about 18 kg |
| Can carry | 5 kg | 2 to 4 kg, depending on how far it reaches | 3 kg |
| Reach | 85 cm | 90 cm | 86 cm |
| Arm's base, seen from the person's eyes | 96 cm in front, 53 cm below, 16 cm to their left | 59 cm in front, 70 cm below, 26 cm to their left | 84 cm in front, 65 cm below, 39 cm to their left |
| The base's x axis points to | the person's left | the person's left | the person's right |
| Closest the moving arm or phone gets to the person | 35 cm | 36 cm | 28 cm |
| Least room to a joint limit | 42 degrees (joint 3) | 13 degrees (joint 4) | 19 degrees (joint 4) |
| Fastest joint, of what the maker allows | 82 of 180 degrees/s | **108 of 80 degrees/s** | 70 of 125 degrees/s |

Weight, load, reach, and limits are from the makers: UR5 ([overview](https://www.universal-robots.com/media/1801303/eng_199901_ur5_tech_spec_web_a4.pdf), [limits](https://github.com/UniversalRobots/Universal_Robots_ROS2_Description/blob/rolling/config/ur5/joint_limits.yaml)), Kinova Gen3 ([user guide](https://csis.pace.edu/robotlab/papers/Gen3Manual.pdf), [limits](https://github.com/Kinovarobotics/ros2_kortex/blob/main/kortex_description/arms/gen3/7dof/urdf/gen3_macro.xacro)), and Franka Panda ([overview](https://www.generationrobots.com/media/panda-franka-emika-datasheet.pdf), [limits](https://frankarobotics.github.io/docs/robot_specifications.html)).

### Which arm to choose

From these numbers, the Kinova Gen3 fits best if the arm should ride on the wheelchair, and the UR5 if it can stand in a fixed place, such as at a desk.

- **UR5:** has the most freedom to move: every joint stays at least 42 degrees from its limit and below half of its top speed. It is heavy and needs a firm stand in front of the person.
- **Kinova Gen3:** weighs less than half as much as the others, and its base stands closest to the person. It needs slower moves than in the simulation: with 2 seconds for each move, joint 4 turns faster than a real one can. With 4 seconds, it stays at 51 of 80 degrees per second.
- **Franka Panda:** gets the closest to the person, and joint 4 comes close to its limit when reading from the right.

All three can carry the phone and a gripper. The Robotiq 2F-85 that the UR5 and the Kinova use here weighs about 0.9 kg.

An arm can also stand beside the person, as in the Isaac Lab version. There, its base is 42 cm to the left of the person's eyes, 29 cm in front of them, and 58 cm below, which keeps the space in front of the person free. From there, a real Kinova would miss some of that version's positions by up to 3 cm, because its joint 6 does not bend far enough.

### Before you use a real arm

- **Start without a person.** Later, have someone next to the arm who can stop it at any time. The person in the wheelchair may not be able to reach an emergency stop or move out of the way.
- **Check the path for collisions.** The scripts do not do this, and every person and wheelchair is different.
- **Place the base as in the table.** The joint angles only fit if the base stands in the same spot and is turned the same way. Otherwise, move the arm in the script to where your base stands, and run it again to get new angles.
- **Check how the phone is mounted.** Its middle is 16 cm in front of the arm's flange on the UR5 and the Kinova, and 12 cm on the Franka. On the Franka, the phone is upside down in the gripper, so that it is upright for the person.
- **Check how the gripper is mounted,** because that decides the angle of the last joint. In RCareWorld, the Kinova's gripper is mounted a quarter turn away from where [Kinova's own description](https://github.com/Kinovarobotics/ros2_kortex/blob/main/kortex_description/grippers/robotiq_2f_85/urdf/robotiq_2f_85_macro.xacro) puts it. If yours is mounted the way Kinova describes it, turn joint 7 by 90 degrees.
- **Go straight to the unlock position.** The poses that the scripts start from are made for the simulator, and the Kinova's is out of reach for a real one.

### The measurements file

[measurements.csv](measurements.csv) has one row for each simulator, arm, and position:

| Columns | Meaning |
| --- | --- |
| `joint_1_deg` to `joint_7_deg` | Joint angles, as in the tables above |
| `flange_x_m` to `flange_qz` | Where the arm's flange is, measured from the arm's base: position in metres and angle as a quaternion (w, x, y, z) |
| `base_in_front_of_eyes_cm` to `base_turn_deg` | Where the arm's base stands, seen from the person's eyes. The turn is the angle from the direction the person faces to the base's x axis, counterclockwise from above |
| `phone_to_eyes_cm` | Distance from the middle of the phone to the person's eyes |
| `distance_from_target_cm`, `angle_from_target_deg`, `time_s` | How close the arm gets to its target, and how long the phone takes to stay within 1 cm of where it stops |
| `fastest_joint` to `joint_speed_limit_deg_per_s` | The joint that comes closest to the maker's speed limit, its top speed, and that limit |
| `room_to_joint_limit_deg` | Distance to the nearest joint limit of the real arm. If it is below zero, a real arm cannot do it |

- **Left and right** are named as in each version: as seen when facing the person in RCareWorld and MuJoCo, and the person's own in Isaac Lab.
- **Isaac Lab rows** are from runs with at least 8 seconds for each position, so that the arms come to rest. In the published scripts, which move on after 3 to 5 seconds, the joint angles differ, most of all in the UR5's last three joints. Only the joint speeds are from the published scripts.
- **Real limits:** in Isaac Lab, the Kinova bends joint 6 past the limit of a real one at every position except below.
- **UR5e:** the MuJoCo rows are for this newer arm. It is built differently from the UR5, for example with a shoulder that is 7 cm higher, so the two need different joint angles.

## License

Apache License 2.0; see [LICENSE](LICENSE). RCareWorld is developed by the EmPRISE Lab; see [NOTICE](NOTICE) for attribution.

The `isaac_lab` folder is based on Isaac Lab and uses its BSD 3-Clause License; see [isaac_lab/LICENSE](isaac_lab/LICENSE). The robot models belong to their makers and are not part of this repository.
