from setuptools import setup, find_packages
from glob import glob

package_name = 'amrnew'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', [
            'launch/gazebo_launch.py',
            'launch/launch.py',
        ]),
        ('share/' + package_name + '/urdf', [
            'urdf/amrnew.xacro',
        ]),
        ('share/' + package_name + '/rviz', [
            'rviz/default.rviz',
        ]),
        ('share/' + package_name + '/worlds', [
            'worlds/world.sdf',
        ]),
        ('share/' + package_name + '/meshes/collision', glob('meshes/collision/*')),
        ('share/' + package_name + '/meshes/visual', glob('meshes/visual/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Sabarishh',
    maintainer_email='sabarishh.04@gmail.com',
    description='four wheel traction',
    license='MIT',
    entry_points={
        'console_scripts': [
            'odom_tf_publisher=amrnew.odom_tf_publisher:main',
        ],
    },
)