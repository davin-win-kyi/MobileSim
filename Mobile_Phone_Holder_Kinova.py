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
    # Slide the arm 35 cm along its table so it can reach all 5 positions
    robot.SetTransform(position=[-0.185, -0.003, -0.205])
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

    default_position = env.GetAttr(1).data["position"]

    # Starting pose, set at once (duration 0). With the gripper folded back as far
    # as it goes, the elbow always bends the same way: away from the person. From
    # straight up, it could fold toward them instead.
    # Simulator only: the wrist (joint 6) bends to 128 degrees here, but a real
    # Gen3 stops at about 120.
    robot.IKTargetDoRotate(rotation=[0, 90, -125], duration=0)
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.35,
            default_position[1] + 0.15,
            default_position[2] + 0.45,
        ],
        duration=0,
    )
    env.step(2)

    # Point the gripper up first, so that the wrist does not have to flip over
    robot.IKTargetDoRotate(
        rotation=[0, 90, 40],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.15,
            default_position[1] + 0.05,
            default_position[2] + 0.30,
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()

    # Unlock Position
    robot.IKTargetDoRotate(
        rotation=[-80, 90, 0],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.35,
            default_position[1] - 0.05,
            default_position[2] + 0.00,
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Unlock")

    # Reading Above position
    robot.IKTargetDoRotate(
        rotation=[-100, 90, 0],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.35,
            default_position[1] + 0.20,
            default_position[2] + 0.00,
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Reading above")

    # Reading Below position
    robot.IKTargetDoRotate(
        rotation=[-60, 90, 0],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.35,
            default_position[1] - 0.30,
            default_position[2] + 0.00,
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Reading below")

    # Reading from the left
    robot.IKTargetDoRotate(
        rotation=[-80, 110, 0],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.35,
            default_position[1] - 0.05,
            default_position[2] - 0.25,
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Reading from the left")

    # Reading from the right
    robot.IKTargetDoRotate(
        rotation=[-80, 70, 0],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.35,
            default_position[1] - 0.05,
            default_position[2] + 0.25,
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
