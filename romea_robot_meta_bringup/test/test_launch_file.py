# Copyright 2022 INRAE, French National Research Institute for Agriculture, Food and Environment
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.


import os
import subprocess

from ament_index_python import get_package_prefix
import pytest
from ruamel.yaml import YAML


@pytest.fixture(scope="module")
def launch():

    exe = (
        get_package_prefix("romea_robot_meta_bringup")
        + "/lib/romea_robot_meta_bringup/generate_launch_file.py"
    )

    meta_description_file_path = os.path.join(os.getcwd(), "test_robot_meta_bringup.yaml")

    return YAML().load(
        subprocess.check_output(
            [
                exe,
                "robot_namespace:robot",
                "meta_description_file_path:" + meta_description_file_path,
            ],
            encoding="utf-8",
        )
    )["launch"]


def test_launch_mode(launch):
    assert launch[0] == {"arg": {"name": "mode", "default": "live"}}


def test_launch_components_count(launch):
    assert len(launch) == 7


def test_joystick_launch_file(launch):
    assert launch[1]["include"]["file"] == (
        "$(find-pkg-share romea_joystick_meta_bringup)/launch/joystick.launch.py"
    )


def test_mobile_base_launch_file(launch):
    assert launch[2]["include"]["file"] == (
        "$(find-pkg-share romea_mobile_base_meta_bringup)/launch/mobile_base.launch.py"
    )


def test_lidar_launch_file(launch):
    assert launch[3]["include"]["file"] == (
        "$(find-pkg-share romea_lidar_meta_bringup)/launch/lidar.launch.py"
    )


def test_gps_launch_file(launch):
    assert launch[4]["include"]["file"] == (
        "$(find-pkg-share romea_gps_meta_bringup)/launch/gps.launch.py"
    )


def test_imu_launch_file(launch):
    assert launch[5]["include"]["file"] == (
        "$(find-pkg-share romea_imu_meta_bringup)/launch/imu.launch.py"
    )


def test_arm_launch_file(launch):
    assert launch[6]["include"]["file"] == (
        "$(find-pkg-share romea_arm_meta_bringup)/launch/arm.launch.py"
    )


def test_launch_robot_namespace(launch):
    for entry in launch[1:]:
        arguments = {arg["name"]: arg["value"] for arg in entry["include"]["arg"]}
        assert arguments["robot_namespace"] == "robot"


def test_launch_component_mode(launch):
    for entry in launch[1:]:
        arguments = {arg["name"]: arg["value"] for arg in entry["include"]["arg"]}
        assert arguments["mode"] == "$(var mode)"


def test_launch_meta_description_file_paths(launch):
    for entry in launch[1:]:
        paths = [
            arg["value"] for arg in entry["include"]["arg"]
            if arg["name"].endswith("meta_description_file_path")
        ]
        assert paths
        for path in paths:
            assert os.path.isfile(path)
