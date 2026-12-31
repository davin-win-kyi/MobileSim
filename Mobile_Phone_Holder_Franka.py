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

    # Unlock Position
    default_position = env.GetAttr(1).data["position"]
    robot.IKTargetDoRotate(
        rotation=[-25, 10, 90],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.35,
            default_position[1] + 0.65,
            default_position[2] - 0.25,
        ],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.35,
            default_position[1] + 0.10,
            default_position[2] - 0.25,
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Unlock")

    # Reading Above position
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.35,
            default_position[1] + 0.20,
            default_position[2] - 0.25,
        ],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoRotate(
        rotation=[-25, 10, 110],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Reading above")

    # Reading Below position
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.25,
            default_position[1] - 0.10,
            default_position[2] + 0.05,
        ],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoRotate(
        rotation=[-45, 10, 65],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Reading below")

    # Reading from the left
    robot.IKTargetDoMove(
        position=[
            default_position[0] + 0.50,
            default_position[1],
            default_position[2] + 0.05,
        ],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoRotate(
        rotation=[-45, 10, 90],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Reading from the left")

    # Reading from the right
    robot.IKTargetDoMove(
        position=[
            default_position[0] + 0.50,
            default_position[1] + 0.20,
            default_position[2] - 0.95,
        ],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoRotate(
        rotation=[-45, 30, 90],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Reading from the right")

    env.Pend()
    env.close()


if __name__ == "__main__":
    _main()
