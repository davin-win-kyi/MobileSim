from phone_holder_setup import start_env

"""
Description: The following program will be running the
mobile phone holder enviornment with the use of a UR5
robot and will be executing 5 seperate positions.
"""


def _main():
    # Initialize UR5 Mobile Phone Holder Enviornment
    env = start_env("ur5")

    # Initialize UR5 Robot
    robot = env.GetAttr(184297)
    env.step()

    # Initialize UR5 Robot Gripper
    gripper = env.GetAttr(1842970)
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
    robot.IKTargetDoMove(
        position=[
            default_position[0],
            default_position[1] + 0.40,
            default_position[2] - 0.10,
        ],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0],
            default_position[1],
            default_position[2] - 0.10,
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Unlock")

    # Reading Above position
    default_position = env.GetAttr(1).data["position"]
    robot.IKTargetDoMove(
        position=[
            default_position[0],
            default_position[1] + 0.15,
            default_position[2] - 0.10,
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Reading above")

    # Reading Below position
    default_position = env.GetAttr(1).data["position"]
    robot.IKTargetDoMove(
        position=[
            default_position[0],
            default_position[1] - 0.05,
            default_position[2] - 0.10,
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Reading below")

    # Reading from the left
    default_position = env.GetAttr(1).data["position"]
    robot.IKTargetDoMove(
        position=[
            default_position[0],
            default_position[1],
            default_position[2] - 0.20,
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Reading from the left")

    # Reading from the right
    default_position = env.GetAttr(1).data["position"]
    robot.IKTargetDoMove(
        position=[
            default_position[0],
            default_position[1] + 0.00,
            default_position[2] + 0.05,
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
