import os                                                                    #For OS paths
from ament_index_python.packages import get_package_share_directory          #Searching ament packages
from launch import LaunchDescription 
from launch_ros.actions import Node                                          #Node definition for launching
from launch.actions import SetEnvironmentVariable, IncludeLaunchDescription
from launch.substitutions import TextSubstitution                            #Handling URDF mesh paths
from launch.launch_description_sources import PythonLaunchDescriptionSource, AnyLaunchDescriptionSource  #Handles xml and python launch descriptions

def generate_launch_description():
    amr_slam_share_dir = get_package_share_directory('AMR_SLAM')
    urdf_source_path = os.path.join(amr_slam_share_dir, 'URDF', 'robot.urdf')
    with open(urdf_source_path, 'r') as urdf_file:
        robot_description_content = urdf_file.read()
    installed_urdf_assets_path = os.path.join(amr_slam_share_dir, 'URDF', 'assets')
    ros_package_prefix = "package://AMR_SLAM/URDF/assets/"
    absolute_assets_prefix = installed_urdf_assets_path + os.sep
    
    robot_description_content = robot_description_content.replace(
        ros_package_prefix,
        absolute_assets_prefix
    )

    set_gazebo_resource_path = SetEnvironmentVariable(
        name='GZ_SIM_RESOURCE_PATH',
        value=[
            os.path.join(amr_slam_share_dir, 'URDF'), 
            os.path.join(amr_slam_share_dir, 'URDF', 'assets'),    
            os.environ.get('GZ_SIM_RESOURCE_PATH', '')   
        ]
    )

    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': robot_description_content,
                     'use_sim_time': True}]
    )

    spawn_entity_node = Node(
        package='ros_gz_sim',
        executable='create',
        name='spawn_robot',
        output='screen',
        arguments=[
            '-string', robot_description_content, 
            '-name', 'amr_robot',                
            '-x', '0.0', '-y', '0.0', '-z', '0.0' 
        ]
    )

    #For some reason, the lidar plugin changes Frame ID for lidar to amr_robot/chassisass/lidar rather than lidar_link
    #This node publishes a zero transform between lidar_link and amr_robot/chassisass/lidar
    lidar_transform_node = Node(
            package="tf2_ros",
            executable="static_transform_publisher",
            name="fake_lidar_transform",
            arguments=["0", "0", "0", "0", "0", "0", "lidar_link", "amr_robot/chassisass/lidar"]
    )

    #ros_gz_bridge node to bridge topics b/w ros and gz
    bridge_params = os.path.join(get_package_share_directory('AMR_SLAM'),'config','bridge_param.yaml')
    ros_gz_bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        name='gzbridge',
        output='screen',
        arguments=['--ros-args', '-p', f'config_file:={bridge_params}',]   #From ros_gz_bridge docs
    )

    #ros_bridge_server exposes topics to other devices 
    rosbridge_path = os.path.join(get_package_share_directory('rosbridge_server'),'launch','rosbridge_websocket_launch.xml') #Path to launch file
    ros_bridge= IncludeLaunchDescription(AnyLaunchDescriptionSource(rosbridge_path)) #Creating launch file

    #Teleoperation node
    teleop= Node(
        package="AMR_SLAM",
        executable="teleop_node"
        )

    return LaunchDescription([
        set_gazebo_resource_path,       
        # gazebo_server_launch,           
        robot_state_publisher_node,     
        spawn_entity_node,              
        teleop,
        lidar_transform_node, 
        ros_gz_bridge,
        ros_bridge, 
    ])