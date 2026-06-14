import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'elso_csomagom'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
        (os.path.join('share', package_name, 'urdf'), glob('urdf/*.xacro')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='zotya',
    maintainer_email='zotya@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'hello_node = elso_csomagom.hello_jancsi:main',
            'publisher_node = elso_csomagom.publisher_node:main',
            'subscriber_node = elso_csomagom.subscriber_node:main'
        ],
    },
)
