# Copyright (c) 2022-2025, The Isaac Lab Project Developers.
# All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

"""Isaac Lab tasks in which a robot arm holds a phone for a person in a power wheelchair.

Importing this package registers two tasks for each arm: ``Isaac-PhoneHolder-<arm>-IK-Abs-v0``, which the
``mobile_phone_holder_*.py`` scripts use, and ``Isaac-PhoneHolder-<arm>-Teleop-v0``, which ``teleop.py`` uses.
"""

from . import franka, kinova, ur5  # noqa: F401
