from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import ExecuteProcess
from launch_ros.substitutions import FindPackageShare
from launch.substitutions import Command
import os

def generate_launch_description():
    # Package paths
    pkg_share = FindPackageShare('amrnew').find('amrnew')
    xacro_file = os.path.join(pkg_share, 'urdf', 'amrnew.xacro')
    rviz_config = os.path.join(pkg_share, 'rviz', 'default.rviz')
    world_file = os.path.join(pkg_share, 'worlds', 'world.sdf')
    
    return LaunchDescription([
        # 1. Launch Ignition Gazebo with world.sdf
        ExecuteProcess(
            cmd=['ign', 'gazebo', '-v', '4', '--render-engine', 'ogre2', world_file],
            output='screen'
        ),
        
        # 2. Publish robot_description from URDF/Xacro
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            parameters=[{
                'robot_description': Command(['xacro ', xacro_file]),
                'use_sim_time': True
            }]
        ),
        
        # 3. Spawn robot in Gazebo (2s delay to ensure Gazebo is ready)
        ExecuteProcess(
            cmd=['bash', '-c',
                 'sleep 2 && ros2 run ros_gz_sim create '
                 '-name achu -topic robot_description -allow_renaming true '
                 '-x 1.0 -y 0.5 -z 0.2 -R 0 -P 0 -Y 1.57'],
            output='screen'
        ),
        
        # 4. Bridge ROS <-> Gazebo topics (cmd_vel, odom, lidar scan)
        Node(
            package='ros_gz_bridge',
            executable='parameter_bridge',
            arguments=[
                '/cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist',
                '/model/achu/odom@nav_msgs/msg/Odometry@gz.msgs.Odometry',
                '/model/achu/lidar/scan@sensor_msgs/msg/LaserScan@gz.msgs.LaserScan',
            ],
            output='screen'
        ),
        
        # 5. Odom to TF publisher (converts /model/achu/odom to odom->base_link tf)
        Node(
            package='amrnew',
            executable='odom_tf_publisher',
            name='odom_tf_publisher',
            output='screen',
            remappings=[
                ('/odom', '/model/achu/odom'),
            ]
        ),
        
        # 6. Launch RViz2 with config file
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            arguments=['-d', rviz_config],
            output='screen'
        ),
        
        # 7. Teleop keyboard node
        Node(
            package='teleop_twist_keyboard',
            executable='teleop_twist_keyboard',
            name='teleop_twist_keyboard',
            prefix='xterm -e',
            output='screen',
            remappings=[
                ('cmd_vel', '/cmd_vel')
            ]
        ),
    ])
