import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration

# Paths relative to project root (two levels above launch/components/)
_this_dir = os.path.dirname(os.path.abspath(__file__))
_project_dir = os.path.dirname(os.path.dirname(_this_dir))
_default_map = os.path.join(_project_dir, 'map.yaml')
_default_nav2_params = os.path.join(_project_dir, 'config', 'nav2_params.yaml')


def generate_launch_description():
    use_sim_time = LaunchConfiguration('use_sim_time')
    map_yaml = LaunchConfiguration('map')
    params_file = LaunchConfiguration('params_file')

    nav2_bringup_dir = get_package_share_directory('nav2_bringup')

    localisation = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(nav2_bringup_dir, 'launch', 'localization_launch.py')
        ),
        launch_arguments={
            'use_sim_time': use_sim_time,
            'map': map_yaml,
            'params_file': params_file,
            'autostart': 'true',
        }.items(),
    )

    return LaunchDescription([
        DeclareLaunchArgument('use_sim_time', default_value='true'),
        DeclareLaunchArgument(
            'map',
            default_value=_default_map,
            description='Full path to map YAML file',
        ),
        DeclareLaunchArgument(
            'params_file',
            default_value=_default_nav2_params,
            description='Full path to Nav2 params YAML',
        ),
        localisation,
    ])
