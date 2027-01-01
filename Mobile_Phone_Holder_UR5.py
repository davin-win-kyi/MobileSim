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
    # Move the arm in front of the person so it can reach all 5 positions
    robot.SetTransform(position=[0.0, 0.163, -0.45])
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

    default_position = env.GetAttr(1).data["position"]

    # Lift the phone first, so that the arm's elbow always bends the same way
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.55,
            default_position[1],
            default_position[2] + 0.55,
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()

    # Unlock Position
    # Every rotation turns the arm's last link. The gripper is mounted on it at
    # 90 degrees.
    robot.IKTargetDoRotate(
        rotation=[-10, -90, 180],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.55,
            default_position[1] - 0.05,
            default_position[2] - 0.15,
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Unlock")

    # Reading Above position
    robot.IKTargetDoRotate(
        rotation=[10, -90, 180],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.55,
            default_position[1] + 0.20,
            default_position[2] - 0.15,
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Reading above")

    # Reading Below position
    robot.IKTargetDoRotate(
        rotation=[-30, -90, 180],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.55,
            default_position[1] - 0.30,
            default_position[2] - 0.15,
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Reading below")

    # Reading from the left
    robot.IKTargetDoRotate(
        rotation=[-10, -70, 180],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.55,
            default_position[1] - 0.05,
            default_position[2] - 0.40,
        ],
        duration=2,
        speed_based=False,
    )
    robot.WaitDo()
    env.report("Reading from the left")

    # Reading from the right
    robot.IKTargetDoRotate(
        rotation=[-10, -110, 180],
        duration=2,
        speed_based=False,
    )
    robot.IKTargetDoMove(
        position=[
            default_position[0] - 0.55,
            default_position[1] - 0.05,
            default_position[2] + 0.10,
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
