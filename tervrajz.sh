#!/bin/bash
export ROS_LOCALHOST_ONLY=1
source /opt/ros/iron/setup.bash
export URDF=$(cat /home/zotya/jancsi_ws/robot.urdf)
ros2 run robot_state_publisher robot_state_publisher --ros-args -p robot_description="$URDF" -p use_sim_time:=true
