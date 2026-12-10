# Kaplumbağayla Yıldız Çizme (`yildiz_py`)

ROS 2 Humble ve `turtlesim` kullanılarak kaplumbağayı `(3.0, 3.0)` başlangıç konumuna (0° yönelim) götüren, `/clear` servisi ile ekranı temizleyen ve parametrik `kenar` uzunluğuyla 5 köşeli yıldız çizen paket.

## Kurulum ve Derleme

```bash
cd ~/ros2_ws
colcon build --packages-select yildiz_py
source install/setup.bash
ros2 run turtlesim turtlesim_node
ros2 run yildiz_py yildiz_ciz
ros2 run yildiz_py yildiz_ciz --ros-args -p kenar:=3.0
