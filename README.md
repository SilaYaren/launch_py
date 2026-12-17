# İki Kaplumbağa Launch Dosyası

## Çalıştırma Komutları

cd ~/ros2_ws
colcon build --packages-select launch_py
source install/setup.bash
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=1.5 hiz2:=3.0

## rqt_graph Komutu

source ~/ros2_ws/install/setup.bash
rqt_graph
