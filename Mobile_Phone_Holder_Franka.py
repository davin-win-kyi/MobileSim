from phone_holder_setup import start_env

"""
Description: The following program will be running the
mobile phone holder enviornment with the use of a
Franka_Panda robot and will be executing 5 seperate positions.
"""


def _main():
    # Initialize Franka_Panda Mobile Phone Holder Enviornment
    env = start_env("franka")

    # Initialize Franka_Panda Robot
    robot = env.GetAttr(639787)
    # Put the arm in front of the person and turn it around so it can reach all
    # 5 positions
    robot.SetTransform(position=[0.45, 0.0, -0.05], rotation=[0, 180, 0])
    env.step()

    # Initialize Franka Robot Gripper
    gripper = env.GetAttr(6397870)
    gripper.GripperClose()
    env.step(50)

    """
    Following Below are 5 actions that the Phone Holder will do:
    1. In front position: Unlock Position
    2. Top phone position: Reading Above position
    3. Down Up Position: Reading Below position
    4. Left Angled Position: Reading from the left
    5. Right Angled Position: Reading from the right
    """

    default_position = env.GetAttr(1).data["position"]

    # The arm starts out straight up. Move the gripper forward, then down, so that
    # the elbow always bends the same way
    robot.IKTargetDoMove(
        position=[
            default_position[0] + 0.25,
            default_position[1] + 0.30,
            default_position[2] + 0.15,
        ],
        duration=1,
        speed_based=False,
    )
    robot.WaitDo()
    robot.IKTargetDoMove(
        position=[
            default_position[0] + 0.25,
            default_position[1] + 0.10,
            default_position[2] - 0.05,
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()

    # Unlock Position
    # Every rotation turns the arm's last link. The gripper is mounted on it at
    # 45 degrees.
    robot.IKTargetDoRotate(
        rotation=[44, -170, -76],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0],
            default_position[1] - 0.10,
            default_position[2],
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Unlock")

    # Reading Above position
    robot.IKTargetDoRotate(
        rotation=[44, 170, -104],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0],
            default_position[1] + 0.14,
            default_position[2],
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Reading above")

    # Reading Below position
    robot.IKTargetDoRotate(
        rotation=[38, -153, -51],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0],
            default_position[1] - 0.34,
            default_position[2],
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Reading below")

    # Reading from the left
    robot.IKTargetDoRotate(
        rotation=[44, -150, -76],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0],
            default_position[1] - 0.10,
            default_position[2] - 0.24,
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Reading from the left")

    # Reading from the right
    robot.IKTargetDoRotate(
        rotation=[44, 170, -76],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0],
            default_position[1] - 0.10,
            default_position[2] + 0.24,
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Reading from the right")

    env.Pend()
    env.close()


if __name__ == "__main__":
    _main()
