cmake_minimum_required(VERSION 3.5)
project(romea_robot_meta_bringup)

# Default to C++14
if(NOT CMAKE_CXX_STANDARD)
  set(CMAKE_CXX_STANDARD 17)
endif()

find_package(ament_cmake REQUIRED)
find_package(ament_cmake_python REQUIRED)

install(
  DIRECTORY launch
  DESTINATION share/${PROJECT_NAME}
)

ament_python_install_package(romea_robot_meta_bringup)

install(PROGRAMS
  scripts/generate_configuration_file.py
  scripts/generate_launch_file.py
  scripts/generate_urdf_description.py
  DESTINATION lib/${PROJECT_NAME}
)

if(BUILD_TESTING)
  find_package(ament_cmake_pytest REQUIRED)
  find_package(ament_lint_auto REQUIRED)
  set(ament_cmake_flake8_CONFIG_FILE "${CMAKE_SOURCE_DIR}/../.flake8")
  list(APPEND AMENT_LINT_AUTO_EXCLUDE ament_cmake_copyright)
  ament_lint_auto_find_test_dependencies()

  foreach(component robot mobile_base joystick lidar gps imu arm)
    configure_file(
      test/robot/test_${component}_meta_bringup.yaml
      robot/test_${component}_meta_bringup.yaml
      COPYONLY
    )
  endforeach()

  foreach(generator configuration_file launch_file urdf_description)
    ament_add_pytest_test(test_${generator} test/test_${generator}.py
      WORKING_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/robot"
    )
  endforeach()
endif()

ament_package()
