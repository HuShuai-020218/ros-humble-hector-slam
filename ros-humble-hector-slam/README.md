# ros-humble-hector-slam

ROS2 Humble wrapper/meta-package for Hector SLAM.

## Build
```
mkdir -p ~/ros2_humble_ws/src
cd ~/ros2_humble_ws/src
# copy this package here
cd ..
colcon build --symlink-install
source install/setup.bash
```

## Run
```
ros2 launch ros_humble_hector_slam hector_slam_launch.py
```

## Packaging (optional)
Use `bloom-generate` and `bloom-release` to create Debian package `ros-humble-hector-slam`.
