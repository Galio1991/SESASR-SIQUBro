# Copyright 2026 SESASR Group 203 (SIQUBro)
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.


"""Launch Jin's Task 1 EKF independently from the group's existing EKF.

ros2 launch lab04_pkg jin_ekf.launch.py
ros2 launch lab04_pkg jin_ekf.launch.py robot:=real
ros2 launch lab04_pkg jin_ekf.launch.py robot:=real output_topic:=/ekf
"""

import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def make_node(context):
    """Select parameters and optional topic/time overrides."""
    robot = LaunchConfiguration("robot").perform(context)
    if robot not in ("sim", "real"):
        raise ValueError("robot must be 'sim' or 'real'")
    config = os.path.join(
        get_package_share_directory("lab04_pkg"), "config", f"jin_{robot}.yaml"
    )
    overrides = {
        "output_topic": LaunchConfiguration("output_topic").perform(context)
    }
    sim_time = LaunchConfiguration("use_sim_time").perform(context).lower()
    if sim_time in ("true", "false"):
        overrides["use_sim_time"] = sim_time == "true"
    return [
        Node(
            package="lab04_pkg",
            executable="jin_ekf_node",
            name="jin_ekf_node",
            parameters=[config, overrides],
            output="screen",
            emulate_tty=True,
        )
    ]


def generate_launch_description():
    """Provide simulation, real-robot and bag-replay launch options."""
    return LaunchDescription(
        [
            DeclareLaunchArgument("robot", default_value="sim"),
            DeclareLaunchArgument("output_topic", default_value="/ekf_jin"),
            DeclareLaunchArgument("use_sim_time", default_value=""),
            OpaqueFunction(function=make_node),
        ]
    )
