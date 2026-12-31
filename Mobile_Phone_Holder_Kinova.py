from phone_holder_setup import start_env


"""
Description: The following program will be running the mobile
phone holder enviornment with the use of a Kinova robot and 
will be executing 5 seperate positions.
"""


def _main():
    # Initialize Kinova Mobile Phone Holder Enviornment
    env = start_env("kinova")

    # Initialize Kinova Robot
    robot = env.GetAttr(221584)
    env.step()

    # Initialize Kinova Robot Gripper
    gripper = env.GetAttr(2215840)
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
        rotation=[0, 0, 90],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.75,
            default_position[1] + 0.40,
            default_position[2] - 0.10,
        ],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.75,
            default_position[1] + 0.10,
            default_position[2] - 0.10,
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Unlock")

    # Reading Above position
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.75,
            default_position[1] + 0.30,
            default_position[2] - 0.10,
        ],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoRotate(
        rotation=[0, 0, 105],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Reading above")

    # Reading Below position
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.75,
            default_position[1] - 0.10,
            default_position[2] - 0.10,
        ],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoRotate(
        rotation=[0, 0, 75],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Reading below")

    # Reading from the left
    robot.IKTargetDoRotate(
        rotation=[0, 0, 90],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.75,
            default_position[1] + 0.10,
            default_position[2] - 0.20,
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Reading from the left")

    # Reading from the right
    robot.IKTargetDoRotate(
        rotation=[0, -20, 90],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.75,
            default_position[1] + 0.10,
            default_position[2] + 0.15,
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
