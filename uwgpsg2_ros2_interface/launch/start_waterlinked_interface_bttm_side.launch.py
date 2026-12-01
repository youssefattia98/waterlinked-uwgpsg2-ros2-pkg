import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch_ros.actions import Node

from launch.substitutions import LaunchConfiguration
from launch.actions import DeclareLaunchArgument
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    waterlinked_node_params = os.path.join(
        get_package_share_directory('uwgpsg2_ros2_interface'),
        'config',
        'waterlinked_node_params.yaml'
        )
        
    ugps_url = LaunchConfiguration('ugps_url')

    waterlinked_localization_node = Node(
            name='waterlinked_ugps',
            package='uwgpsg2_ros2_interface',
            executable='uwgpsg2_ros2_interface',
            output='screen',
            emulate_tty=True,
            parameters=[
                waterlinked_node_params,
                {'waterlinked_url': ParameterValue(ugps_url, value_type=str)},
            ],
            remappings=[
                ('locator_position_relative_wrt_topside',
                 '/auv/ugps/position_relative'),
                ('locator_position_global', '/auv/ugps/position_global'),
                ('locator_position_topside_ned', '/auv/ugps/position_ned'),
            ],
        )

    return LaunchDescription([
        DeclareLaunchArgument(
            'ugps_url',
            default_value='http://192.168.2.94',
            description='Water Linked UGPS G2 HTTP API URL',
        ),
        waterlinked_localization_node,
    ])

