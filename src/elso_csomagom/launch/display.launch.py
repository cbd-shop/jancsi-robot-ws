import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
import xacro

def generate_launch_description():
    # Megkeressük a XACRO fájlt a csomagon belül
    pkg_path = get_package_share_directory('elso_csomagom')
    xacro_file = os.path.join(pkg_path, 'urdf', 'robot.urdf.xacro')
    
    # A ROS 2 lefordítja a matekot a háttérben URDF-re
    doc = xacro.process_file(xacro_file)
    robot_description = {'robot_description': doc.toxml()}

    # Ő sugározza a 3D modellt a Foxglove számára
    node_robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[robot_description]
    )

    # Sima verzió ablak nélkül, hogy biztosan elinduljon
    node_joint_state_publisher = Node(
        package='joint_state_publisher',
        executable='joint_state_publisher',
        name='joint_state_publisher'
    )

    return LaunchDescription([
        node_robot_state_publisher,
        node_joint_state_publisher
    ])