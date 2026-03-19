"""
mapping.launch.py — Full SLAM + Navigation stack for map building.

Components: sim + slam + navigation + rviz
- slam_toolbox (async) provides the map->odom transform and builds the occupancy grid
- nav2 navigation_launch.py provides the planner/controller/BT for waypoint driving
- No AMCL — SLAM is the sole localisation source
"""
import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration

_this_dir = os.path.dirname(os.path.abspath(__file__))
_project_dir = os.path.dirname(_this_dir)
_components_dir = os.path.join(_this_dir, 'components')
_config_dir = os.path.join(_project_dir, 'config')


def generate_launch_description():
    use_sim_time = LaunchConfiguration('use_sim_time')
    slam_params_file = LaunchConfiguration('slam_params_file')
    params_file = LaunchConfiguration('params_file')

    sim = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(_components_dir, 'sim.launch.py')
        ),
        launch_arguments={'use_sim_time': use_sim_time}.items(),
    )

    slam = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(_components_dir, 'slam.launch.py')
        ),
        launch_arguments={
            'use_sim_time': use_sim_time,
            'slam_params_file': slam_params_file,
        }.items(),
    )

    navigation = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(_components_dir, 'navigation.launch.py')
        ),
        launch_arguments={
            'use_sim_time': use_sim_time,
            'params_file': params_file,
        }.items(),
    )

    rviz = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(_components_dir, 'rviz.launch.py')
        ),
        launch_arguments={
            'use_sim_time': use_sim_time,
            'rviz_config': os.path.join(_config_dir, 'mapping.rviz'),
        }.items(),
    )

    return LaunchDescription([
        DeclareLaunchArgument('use_sim_time', default_value='true'),
        DeclareLaunchArgument(
            'slam_params_file',
            default_value=os.path.join(_config_dir, 'slam_params.yaml'),
            description='Full path to slam_toolbox params YAML',
        ),
        DeclareLaunchArgument(
            'params_file',
            default_value=os.path.join(_config_dir, 'nav2_params.yaml'),
            description='Full path to Nav2 params YAML',
        ),
        sim,
        slam,
        navigation,
        rviz,
    ])
