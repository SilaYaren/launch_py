from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    hiz1_arg = DeclareLaunchArgument("hiz1", default_value="1.0")
    hiz2_arg = DeclareLaunchArgument("hiz2", default_value="2.0")

    hiz1 = LaunchConfiguration("hiz1")
    hiz2 = LaunchConfiguration("hiz2")

    param_file = PathJoinSubstitution(
        [FindPackageShare("launch_py"), "config", "kaplumbaga_param.yaml"]
    )

    return LaunchDescription([
        hiz1_arg,
        hiz2_arg,
        Node(
            package="turtlesim",
            executable="turtlesim_node",
            namespace="kt1",
            name="sim",
        ),
        Node(
            package="turtlesim",
            executable="turtlesim_node",
            namespace="kt2",
            name="sim",
        ),
        Node(
            package="launch_py",
            executable="daire_param",
            namespace="kt1",
            name="daire_param",
            parameters=[param_file, {"linear_x": hiz1}],
        ),
        Node(
            package="launch_py",
            executable="daire_param",
            namespace="kt2",
            name="daire_param",
            parameters=[param_file, {"linear_x": hiz2}],
        ),
    ])
