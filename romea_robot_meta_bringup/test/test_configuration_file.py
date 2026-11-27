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


@pytest.fixture(scope="module", params=["false", "true"])
def configuration(request):

    exe = (
        get_package_prefix("romea_robot_meta_bringup")
        + "/lib/romea_robot_meta_bringup/generate_configuration_file.py"
    )

    meta_description_file_path = os.path.join(os.getcwd(), "test_robot_meta_bringup.yaml")

    return YAML().load(
        subprocess.check_output(
            [
                exe,
                "meta_description_file_path:" + meta_description_file_path,
                "extended:" + request.param,
            ],
            encoding="utf-8",
        )
    )


def test_configuration_components(configuration):
    assert set(configuration) == {"base", "lidar", "gps", "imu", "arm"}


def test_base_configuration(configuration):
    assert isinstance(configuration["base"], dict)
    assert configuration["base"]


def test_lidar_configuration(configuration):
    assert isinstance(configuration["lidar"], dict)
    assert configuration["lidar"]


def test_gps_configuration(configuration):
    assert isinstance(configuration["gps"], dict)
    assert configuration["gps"]


def test_imu_configuration(configuration):
    assert isinstance(configuration["imu"], dict)
    assert configuration["imu"]


def test_arm_configuration(configuration):
    assert isinstance(configuration["arm"], dict)
    assert configuration["arm"]
