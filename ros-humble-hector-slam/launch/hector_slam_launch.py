#!/usr/bin/env python3
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    hector = Node(
        package='hector_mapping',
        executable='hector_mapping',
        name='hector_mapping',
        output='screen',
        parameters=[{
            'pub_map_odom_transform': True,
            'map_resolution': 0.05,
            'map_update_distance_threshold': 0.2
        }]
    )
    rviz = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen'
    )
    return LaunchDescription([hector, rviz])
