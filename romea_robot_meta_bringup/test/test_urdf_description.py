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
import xml.etree.ElementTree as ET

from ament_index_python import get_package_prefix
import pytest


@pytest.fixture(scope="module", params=["live", "simulation_gazebo"])
def urdf(request):

    exe = (
        get_package_prefix("romea_robot_meta_bringup")
        + "/lib/romea_robot_meta_bringup/generate_urdf_description.py"
    )

    meta_description_file_path = os.path.join(os.getcwd(), "test_robot_meta_bringup.yaml")

    return ET.fromstring(
        subprocess.check_output(
            [
                exe,
                "robot_namespace:robot",
                "mode:" + request.param,
                "meta_description_file_path:" + meta_description_file_path,
            ],
            encoding="utf-8",
        )
    )


def test_robot_tag(urdf):
    assert urdf.tag == "robot"


def test_unique_link_names(urdf):
    names = [link.get("name") for link in urdf.findall("link")]
    assert len(names) == len(set(names))


def test_base_links(urdf):
    names = [link.get("name") for link in urdf.findall("link")]
    assert any(name.startswith("robot_base_") for name in names)


def test_lidar_links(urdf):
    names = [link.get("name") for link in urdf.findall("link")]
    assert any(name.startswith("robot_lidar_") for name in names)


def test_gps_links(urdf):
    names = [link.get("name") for link in urdf.findall("link")]
    assert any(name.startswith("robot_gps_") for name in names)


def test_imu_links(urdf):
    names = [link.get("name") for link in urdf.findall("link")]
    assert any(name.startswith("robot_imu_") for name in names)


def test_arm_links(urdf):
    names = [link.get("name") for link in urdf.findall("link")]
    assert any(name.startswith("robot_arm_") for name in names)


def test_joint_parent_links(urdf):
    names = [link.get("name") for link in urdf.findall("link")]
    for joint in urdf.findall("joint"):
        assert joint.find("parent").get("link") in names


def test_joint_child_links(urdf):
    names = [link.get("name") for link in urdf.findall("link")]
    for joint in urdf.findall("joint"):
        assert joint.find("child").get("link") in names
