# ROSend

### Designing CAD Model
1. Designed everything from scratch. Wheels imported from GrabCAD. Roller hole not big enough so had to increase bore dia and scale up the rollers.
2. Assembled everything in one assembly as onshape-to-robot doesnt support sub-assemblies.
3. Followed naming convention for correct joint generation.

### URDF: 
1. Joint limits were to small so inceased to prevent roller skidding. 
2. Base link is not dummy hence chassisass inertia is being ignored. **(UNRESOLVED)**
3. No world.sdf file for training robot. Need to add objects manually. **(UNRESOLVED)**

### Plugins: Had to check for plugins for Gazbo 8.9 Harmonic
1. Lidar: 
- Lidar is tilted. **(UNRESOLVED)** 
- Lidar frame ID is amr_robot/chassisass/lidar rather than /lidar_link. Therefor need to publish null transform between these two manually. **(UNRESOLVED)**
2. Camera: Publishing images & camera params. 
- Same problems as Lidar. **(UNRESOLVED)**
- Preprocessing camera images ?? **(UNRESOLVED)**
3. Odom: Publishes ground truth position of robot with lin and angular velocities. 
4. Joint state publisher: Publishing all joint states. 
5. Joint controller system: sends velocity to wheel joints.

###  Nodes: 
1. Teleop Node: Implemented straight and rotation using a simple algorithm.
- Robot doesnt move straight. **(UNRESOLVED)**
2. Data Node: Was planning to collect data here. Might not need as I can directly connect with topic through rosbridge_server.

### Launch file:
1. Robot state publisher: relative transforms between topics, static/ dynamic.
2. Spawn entity: spawn URDF in gazebo
3. gz_server: launch gazebo 
- can't launch gazebo from here **(UNRESOLVED)**
4. ros_gzbridge: bridges topics between gazebo and ros2. 
5. lidar_transform: the forced transform b/w /lidar_link and amr/chassisass...
6. rosbridge_server: the bridge that exposes topics outside ROS
7. teleop node
8. slam_toolbox: converts /lidar scan points to /map and localizes as well
- ros2 launch slam_toolbox online_async_launch.py use_sim_time:=true not publishing on /map. It needs odom frame and transform to baselink. might be the problem. **(UNRESOLVED)**


# LEROBOTend

1. There are main scripts that need to be run in order to teleoperate, record, visualize and train the robot. These main scripts are called through CLI (commented in their respective files)
2. Eg: teleoperate.py calls a loop that sends commands to robot regularly. This is done by intialising Robot and Teleoperator class of specified RobotConfig and TeleoperateConfig (these files define the arguments when calling main scripts).
3. Robot class is an Abstract Base Class that defines methods that are necessary to implement in your own robot class. sim_amr inherits from this and each method needs to be tailored accordingly. 
4. The methods implemented in my robot class would use rolibpy to perform actions like connecting and disconnecting to ros, retrieving data, sending data. 
5. After much research it looks like I only need to retrieve the data files and store it in a dictionary format with appropriate tags for keys. Dont know know much about cameras tho.
6. Cameras, like robot and teleops, will also have Camera and CameraConfig class. 


```text
lerobot/src/lerobot/
│
├── teleoperate.py             			# Main script
│   ├── make_robot_from_config()      	# Args to Robot instance
|   |   |___Robot
|	|	|___RobotConfig					
│   ├── make_teleoperator_from_config() # Args to Teleoperator instance
|   |   |___Teleoperator
|	|	|___TeleoperatorConfig	
│   ├── teleop_loop()                  	# teleop.get_action() → robot.send_action()
│   └── log_rerun_data()               	# logs observation/action data for visualization
│
├── record.py                  			# Main script
│   ├── make_robot_from_config()
│   ├── make_teleoperator_from_config()
│   ├── record_loop()                  	# Loops & stores observations/actions
│   └── save_to_disk()                  # Writes recordings to files / dataset
│
├── replay.py               			# Main script
│   ├── load_recordings()               # Load previously saved observation
│   ├── display_camera_frames()         # Visualizes images from cameras
│   └── plot_motor_trajectories()       # Optional: plots joint positions 
```

# Launch commands:
1. `gz sim empty.sdf`
2. `ros2 launch AMR_SLAM robot_bringup.launch.py`
3. `rviz2`