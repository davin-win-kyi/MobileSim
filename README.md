# MobileSim

**MobileSim was made for users with mobility impairments.** It simulates a robot arm that holds a phone for a person in a power wheelchair and moves it between five viewing positions, so they do not have to hold the phone or reach for it.

There is one script each for the UR5, Kinova Gen3, and Franka Panda arms. The simulation is built on [RCareWorld](https://github.com/empriselab/RCareWorld).

![A woman in a power wheelchair with a robot arm holding a phone in front of her, shown for three arms in five positions each](images/positions.jpg)

The person in the scene is one of RCareWorld's avatars, a woman with a C4-C5 spinal cord injury.

## Positions

Each script moves the phone through the same five positions in order:

1. **Unlock:** in front of the user
2. **Reading above:** raised
3. **Reading below:** lowered
4. **Reading from the left**
5. **Reading from the right**

In the UR5 and Kinova scripts, left and right are as seen when facing the person. In the Franka script they are the person's own left and right.

The tables below show where the phone stops, how long it takes to get there, and how far the arm stops from the position the script asks for. [How to read the numbers](#how-to-read-the-numbers) explains each column.

### UR5

![The UR5 moving the phone through the five positions in front of the person](images/ur5.gif)

| Position | Phone position x, y, z (m) | Time (s) | Distance from target (cm) |
| --- | --- | --- | --- |
| Unlock | 0.04, 0.64, -0.56 | 2.1 | 2 |
| Reading above | 0.00, 0.72, -0.52 | 1.9 | 10 |
| Reading below | 0.05, 0.60, -0.57 | 2.0 | 1 |
| Reading from the left | 0.02, 0.60, -0.63 | 1.9 | 7 |
| Reading from the right | 0.05, 0.65, -0.41 | 2.0 | 0 |

[Download the UR5 video (MP4)](videos/ur5.mp4?raw=true)

### Kinova Gen3

![The Kinova Gen3 moving the phone through the five positions in front of the person](images/kinova.gif)

The phone stays about 50 cm from the person's eyes, with the screen facing them. From unlock, it moves about 20 cm up, down, and to each side.

| Position | Phone position x, y, z (m) | Time (s) | Distance from target (cm) |
| --- | --- | --- | --- |
| Unlock | -0.30, 0.63, -0.47 | 4.2 | 0 |
| Reading above | -0.30, 0.82, -0.48 | 2.0 | 2 |
| Reading below | -0.28, 0.43, -0.47 | 2.1 | 0 |
| Reading from the left | -0.29, 0.61, -0.68 | 2.1 | 3 |
| Reading from the right | -0.30, 0.63, -0.26 | 2.1 | 0 |

[Download the Kinova video (MP4)](videos/kinova.mp4?raw=true)

### Franka Panda

![The Franka Panda moving the phone through the five positions in front of the person](images/franka.gif)

| Position | Phone position x, y, z (m) | Time (s) | Distance from target (cm) |
| --- | --- | --- | --- |
| Unlock | -0.24, 0.67, -0.50 | 2.1 | 22 |
| Reading above | -0.23, 0.69, -0.45 | 1.8 | 29 |
| Reading below | -0.16, 0.63, -0.55 | 2.0 | 14 |
| Reading from the left | 0.40, 0.60, -0.27 | 2.1 | 25 |
| Reading from the right | 0.17, 0.61, -0.52 | 2.0 | 104 |

[Download the Franka video (MP4)](videos/franka.mp4?raw=true)

### How to read the numbers

- **Phone position** is in metres. From the person's point of view, x points forward, y points up, and z points to their left. The scripts measure every target from a reference point at (0.195, 0.656, -0.463).
- **Time** runs from the start of the move until the phone stays within 1 cm of where it stops. The scripts give each move 2 seconds. The Kinova's unlock takes longer because the arm first spends 2 seconds getting into position.
- **Distance from target** is measured from the arm's gripper to the position the script asks for. Four of the 15 targets are farther away than the arm can reach: all of the Franka's except below. The arm then stops as close as it can.
- **A slow computer can change the results.** In one run with a very low frame rate, the Franka reached its below target instead of stopping 14 cm short.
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

A window opens and the arm moves through the five positions in about 20 seconds, holding for 2 seconds at each one. The terminal prints the phone's position and time at every stop. The window then stays open. Press `Ctrl+C` in the terminal to quit.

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
- **Phone angle:** change `rotation` in the `IKTargetDoRotate` calls. It is in degrees. The UR5 script does not set an angle.
- **Speed:** change `duration`, the length of each move in seconds.
- **Kinova start:** the script first moves the arm to (-0.185, -0.003, -0.205), where it can reach all five positions, and bends its elbow away from the person. Keep these steps if you only want to change the positions. The starting pose is for the simulator only: it bends the wrist (joint 6) to about 127 degrees, and a real Gen3 [stops at about 120](https://github.com/Kinovarobotics/ros2_kortex/blob/main/kortex_description/arms/gen3/7dof/urdf/gen3_macro.xacro).

## Using your own Unity scene

Without `--player`, a script connects to a scene that is open in the Unity Editor. This needs a Unity project with the RCareWorld assets, which is not included here. The scene must contain a reference object with ID `1`, which all positions are measured from, and a robot with these IDs:

| Robot | Robot ID | Gripper ID |
| --- | --- | --- |
| UR5 | `184297` | `1842970` |
| Kinova Gen3 | `221584` | `2215840` |
| Franka Panda | `639787` | `6397870` |

The Kinova script also moves the arm, with everything attached to it, to (-0.185, -0.003, -0.205).

1. Open the scene in the Unity Editor.
2. Run the script without any options, for example `python Mobile_Phone_Holder_UR5.py`.
3. When the terminal prints `Waiting for UnityEditor play...`, press **Play** in Unity.

## License

Apache License 2.0; see [LICENSE](LICENSE). RCareWorld is developed by the EmPRISE Lab; see [NOTICE](NOTICE) for attribution.
