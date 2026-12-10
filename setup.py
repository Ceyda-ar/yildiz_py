from setuptools import find_packages, setup

package_name = 'yildiz_py'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Ceyda',
    maintainer_email='ceydaardic202072006@gmail.com',
    description='Kaplumbaga ile 5 koseli yildiz cizen ROS 2 paketi',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'yildiz_ciz = yildiz_py.yildiz_ciz:main',
        ],
    },
)
