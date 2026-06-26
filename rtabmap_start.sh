#!/bin/bash
export ROS_LOCALHOST_ONLY=0
export ROS_DOMAIN_ID=0
export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp
export CYCLONEDDS_URI=file:///home/zotya/cyclonedds.xml

source /opt/ros/iron/setup.bash

echo "Kamera alapú Vizuális Odometria bekapcsolva! QoS=1, Queue=30"

ros2 launch rtabmap_launch rtabmap.launch.py \
    rtabmap_args:="--delete_db_on_start" \
    depth_topic:=/camera/camera_left/aligned_depth_to_color/image_raw \
    rgb_topic:=/camera/camera_left/color/image_raw \
    camera_info_topic:=/camera/camera_left/color/camera_info \
    frame_id:=base_link \
    approx_sync:=true \
    qos:=1 \
    sync_queue_size:=30 \
    topic_queue_size:=30 \
    visual_odometry:=true \
    rviz:=true \
    rtabmap_viz:=false
