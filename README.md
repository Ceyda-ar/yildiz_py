# Kaplumbağayla Yıldız Çizme (`yildiz_py`)

ROS 2 Humble ve `turtlesim` kullanılarak kaplumbağayı `(3.0, 3.0)` başlangıç konumuna (0° yönelim) götüren, `/clear` servisi ile ekranı temizleyen ve parametrik `kenar` uzunluğuyla 5 köşeli yıldız çizen paket.

## Kurulum ve Derleme

```bash
cd ~/ros2_ws
colcon build --packages-select yildiz_py
source install/setup.bash
```

## Çalıştırma Komutları

1. **Turtlesim Düğümünü Başlatma:**
   ```bash
   ros2 run turtlesim turtlesim_node
   ```

2. **Yıldız Çizici Düğümü Çalıştırma (Varsayılan `kenar:=4.0`):**
   ```bash
   ros2 run yildiz_py yildiz_ciz
   ```

3. **Farklı Kenar Uzunluğu Parametresi ile Çalıştırma:**
   ```bash
   ros2 run yildiz_py yildiz_ciz --ros-args -p kenar:=3.0
   ```

## Turtlesim Ekran Görüntüsü
<img width="1737" height="978" alt="Ekran Görüntüsü - 2026-12-11 03-03-03" src="https://github.com/user-attachments/assets/3bf51c33-68c7-4f37-a11d-952079411450" />

