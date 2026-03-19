"""
nav.launch.py — Navigation on a pre-saved map using AMCL localisation.

Components: sim + localisation + navigation + rviz
- AMCL (via nav2_bringup localization_launch.py) provides pose estimates against a static map
- nav2 navigation_launch.py provides the planner/controller/BT
- No SLAM — localisation only, map is fixed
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
    map_yaml = LaunchConfiguration('map')
    params_file = LaunchConfiguration('params_file')

    sim = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(_components_dir, 'sim.launch.py')
        ),
        launch_arguments={'use_sim_time': use_sim_time}.items(),
    )

    localisation = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(_components_dir, 'localisation.launch.py')
        ),
        launch_arguments={
            'use_sim_time': use_sim_time,
            'map': map_yaml,
            'params_file': params_file,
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
        launch_arguments={'use_sim_time': use_sim_time}.items(),
    )

    return LaunchDescription([
        DeclareLaunchArgument('use_sim_time', default_value='true'),
        DeclareLaunchArgument(
            'map',
            default_value=os.path.join(_project_dir, 'map.yaml'),
            description='Full path to map YAML file',
        ),
        DeclareLaunchArgument(
            'params_file',
            default_value=os.path.join(_config_dir, 'nav2_params.yaml'),
            description='Full path to Nav2 params YAML',
        ),
        sim,
        localisation,
        navigation,
        rviz,
    ])
