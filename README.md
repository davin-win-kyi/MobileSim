# Mobile Sim

Mobile Sim simulates a robot arm that holds a phone for its user. The arm moves the phone through five viewing positions, with one script each for the UR5, Kinova Gen3, and Franka Panda. It is built on [RCareWorld](https://github.com/empriselab/RCareWorld).

![The UR5, Kinova, and Franka arms in each of the five phone positions](images/positions.jpg)

## Quick start

You need Linux with a desktop display, [Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/install/index.html), and about 3 GB of free disk space. You do not need Unity. These steps were tested on Ubuntu 22.04 with Python 3.10.

1. Install the system packages:

   ```bash
   sudo apt-get update
   sudo apt-get install git git-lfs libminizip1 libassimp-dev libopenblas-dev liblapack-dev
   git lfs install
   ```

2. Download RCareWorld and its prebuilt simulator. The `phy-robo-care` branch is required.

   ```bash
   GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 -b phy-robo-care https://github.com/empriselab/RCareWorld.git
   cd RCareWorld
   git lfs pull --include "pyrcareworld/pyrcareworld/demo/executable/Player/**"
   ```

3. Install its Python package. Do not use `pip install pyrcareworld`, which installs an older version.

   ```bash
   conda create -y -n rcareworld python=3.10
   conda activate rcareworld
   pip install -e ./pyrcareworld
   cd ..
   ```

4. Download Mobile Sim and run a script:

   ```bash
   git clone https://github.com/davin-win-kyi/mobilesim.git
   cd mobilesim
   python Mobile_Phone_Holder_Kinova.py --player
   ```

A window opens and the arm moves through the five positions in about 15 seconds. The window then stays open so you can look around. Press `Ctrl+C` in the terminal to quit.

## Scripts

| Script | Robot |
| --- | --- |
| `Mobile_Phone_Holder_UR5.py` | UR5 |
| `Mobile_Phone_Holder_Kinova.py` | Kinova Gen3 |
| `Mobile_Phone_Holder_Franka.py` | Franka Panda |

Each script runs the same positions in order:

1. **Unlock:** in front of the user
2. **Reading above:** raised
3. **Reading below:** lowered
4. **Reading from the left**
5. **Reading from the right**

The Kinova and Franka scripts also tilt the phone. The UR5 script only moves it.

`phone_holder_setup.py` holds the start-up code that the three scripts share.

### What to expect with `--player`

- The scene shows the arm, the phone, and a small cube marking the reference point. There is no person or wheelchair.
- The UR5 and Kinova carry the phone on a fixed mount, because they load without a gripper.
- Some positions are beyond an arm's reach, so it stops as close as it can. This is most visible in the Franka's last two positions.

## Using your own Unity scene

Without `--player`, a script connects to a scene that is open in the Unity Editor. This needs a Unity project with the RCareWorld assets, which is not included here. The scene must contain a reference object with ID `1`, which all positions are measured from, and a robot with these IDs:

| Robot | Robot ID | Gripper ID |
| --- | --- | --- |
| UR5 | `184297` | `1842970` |
| Kinova Gen3 | `221584` | `2215840` |
| Franka Panda | `639787` | `6397870` |

1. Open the scene in the Unity Editor.
2. Run the script without any options, for example `python Mobile_Phone_Holder_Kinova.py`.
3. When the terminal prints `Waiting for UnityEditor play...`, press **Play** in Unity.

## Customizing

- **Positions:** change the offsets added to `default_position`. They are in metres.
- **Phone angle:** change `rotation` in the `IKTargetDoRotate` calls. It is in degrees.
- **Speed:** change `duration`, the length of each move in seconds.
- **Another simulator build:** pass its path, as in `--player /path/to/Player.x86_64`.

## License

Apache License 2.0; see [LICENSE](LICENSE). RCareWorld is developed by the EmPRISE Lab; see [NOTICE](NOTICE) for attribution.
