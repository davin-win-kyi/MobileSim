# MobileSim in MuJoCo

[MobileSim](../README.md) simulates a robot arm that holds a phone for a person in a power wheelchair. These recordings show its five positions in [MuJoCo](https://mujoco.org/), another robot simulator. Only the recordings are here, not the code.

![The UR5e moving the phone through the five positions in MuJoCo](../images/mujoco_ur5.gif)

![The Kinova Gen3 moving the phone through the five positions in MuJoCo](../images/mujoco_kinova.gif)

![The Franka Panda moving the phone through the five positions in MuJoCo](../images/mujoco_franka.gif)

Download the videos (MP4): [UR5e](../videos/mujoco_ur5.mp4?raw=true), [Kinova Gen3](../videos/mujoco_kinova.mp4?raw=true), [Franka Panda](../videos/mujoco_franka.mp4?raw=true)

The wheelchair is placed so that the phone is 40 cm from the person's eyes at the first position. The UR5e and the Kinova reach all five of their targets to within 1 cm. The Franka reaches only the one for reading below. Its other four are too far away, as they are [in RCareWorld](../README.md#how-to-read-the-numbers), so there it stops as close as it can. The first arm is a UR5e, the newer version of the UR5. The pole under each arm only stands in for a mount.

The robot models are from [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie). The person is a stock 3D model, [091_Aya](https://3d3d3d.gumroad.com/l/free_091) by Atelier Brown.
