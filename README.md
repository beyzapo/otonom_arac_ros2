# otonom_arac

ROS 2 (Foxy) ile basit bir otonom araç örneği. Hafta 1-2'de yazdığımız hız ve engel fonksiyonlarını ROS 2 node'larına taşıdık.

## Nasıl çalışıyor?

    sensor_node --/arac_hizi (Float64)------> karar_node --/karar (String)--> echo
                --/engel_mesafesi (Float64)->

- **sensor_node** → saniyede bir rastgele hız (30–80 km/sa) ve engel mesafesi (1–40 m) üretip iki ayrı topic'e yayınlıyor.
- **karar_node** → iki topic'i dinliyor, `hiz_kontrol()` ve `engel_karar()` fonksiyonlarını çağırıyor, sonucu `/karar` topic'ine yayınlıyor.

## Karar kuralları

| Durum | Karar |
|---|---|
| Engel 5 m'den yakın | FREN |
| Engel 15 m'den yakın ya da hız 60 km/sa'ten fazla | YAVAŞLA |
| Diğer durumlar | DEVAM |
| 2 saniyeden uzun süredir sensör verisi gelmiyor | FREN |

Hız limiti 50 km/sa. Engel önce kontrol ediliyor çünkü çarpmamak hızdan daha önemli.

## Dosyalar

- `otonom_arac/fonksiyonlar.py` → hiz_kontrol, engel_karar, son_karar (düz Python)
- `otonom_arac/sensor_node.py` → publisher
- `otonom_arac/karar_node.py` → subscriber + publisher

## Çalıştırma

    cd ~/ros2_ws/src
    git clone https://github.com/KULLANICI_ADIN/otonom_arac_ros2.git otonom_arac
    cd ~/ros2_ws
    colcon build --packages-select otonom_arac
    source install/setup.bash

    ros2 run otonom_arac sensor      # 1. terminal
    ros2 run otonom_arac karar       # 2. terminal
    ros2 topic echo /karar           # 3. terminal
