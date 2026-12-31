# Mobile Sim

Mobile Sim simulates a robot arm acting as a mobile phone holder. The arm grips a phone and moves it through five viewing positions relative to a reference object in the scene. It is built on [RCareWorld](https://github.com/empriselab/RCareWorld), with one script for each supported robot.

| Script | Robot | Robot ID | Gripper ID |
| --- | --- | --- | --- |
| `Mobile_Phone_Holder_UR5.py` | UR5 | `184297` | `1842970` |
| `Mobile_Phone_Holder_Kinova.py` | Kinova | `221584` | `2215840` |
| `Mobile_Phone_Holder_Franka.py` | Franka Panda | `639787` | `6397870` |

## Positions

Each script closes the gripper, then runs these in order:

1. **Unlock**: in front of the user
2. **Reading above**: raised
3. **Reading below**: lowered
4. **Reading from the left**
5. **Reading from the right**

The Kinova and Franka scripts also rotate the gripper to angle the phone. The UR5 script changes position only.

## Requirements

- Python 3.10 and `pyrcareworld`, installed by following the [RCareWorld install guide](https://github.com/empriselab/RCareWorld#install-guide)
- The Unity Editor, with an RCareWorld project and a phone holder scene

**The Unity scene is not included in this repository.** Your scene must contain:

- the robot and gripper, with the IDs in the table above
- a reference object with ID `1`, which all target positions are measured from

## Running

1. Open the scene for your robot in the Unity Editor.
2. Activate the Python environment and start the matching script:

   ```bash
   conda activate rcareworld
   python Mobile_Phone_Holder_Kinova.py
   ```

3. When the terminal prints `Waiting for UnityEditor play...`, press **Play** in Unity.
4. After the last position the simulation stays open. Click **EndPend** in the Unity window to finish.

## Customizing

- **Positions:** edit the offsets added to `default_position` in the `IKTargetDoMove` calls.
- **Phone angle:** edit `rotation` in the `IKTargetDoRotate` calls.
- **Speed:** edit `duration`.
- **Different scene:** change the IDs passed to `env.GetAttr(...)`.
- **Built Unity player:** replace `"@editor"` in `executable_file="@editor"` with the path to the executable.

## License and credits

Licensed under the Apache License 2.0; see [LICENSE](LICENSE). RCareWorld is developed by the EmPRISE Lab; see [NOTICE](NOTICE) for attribution.
