from glob import glob
import os 
from setuptools import find_packages, setup


package_name = 'AMR_SLAM'

def get_package_files(directory):
    paths = []
    for (dirpath, dirnames, filenames) in os.walk(directory):
        for filename in filenames:
            file_path_in_src = os.path.join(dirpath, filename)
            paths.append(file_path_in_src)
    return paths

data_files_to_install = [
    ('share/ament_index/resource_index/packages',
        ['resource/' + package_name]),
    ('share/' + package_name, ['package.xml']),
    (os.path.join('share', package_name, 'config'), glob(os.path.join('config', '*.yaml')))
]

launch_files = glob(os.path.join('launch', '*.launch.py'))
for launch_file_path in launch_files:
    data_files_to_install.append(
        (os.path.join('share', package_name, 'launch'), [launch_file_path]),
    )


# --- Add URDF folder contents ---
# This will install 'robot.urdf', 'config.json', and everything inside 'assets/'
urdf_source_directory = 'URDF'
all_urdf_files = get_package_files(urdf_source_directory)

for src_file_path in all_urdf_files:
    relative_path_in_urdf_dir = os.path.relpath(src_file_path, urdf_source_directory)
    destination_subdirectory = os.path.dirname(relative_path_in_urdf_dir)
    destination_dir_in_install = os.path.join(
        'share',
        package_name,
        urdf_source_directory, 
        destination_subdirectory
    )

    data_files_to_install.append(
        (destination_dir_in_install, [src_file_path])
    )


setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=data_files_to_install,
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='mutant',
    maintainer_email='mutant@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
        'teleop_node = AMR_SLAM.teleop:main',
        'data_node = AMR_SLAM.data:main',
        ],
    },
)