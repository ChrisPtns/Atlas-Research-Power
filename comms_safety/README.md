# Comms, Safety & Hardware Sensors

Διασύνδεση επικοινωνιών (LoRa), προωθητήρων (PCA9685) και αισθητήρων με το `src2/`.

## Αρχεία
- `lora_node.py`: E22-900T30D-V2 (868 MHz) τηλεμετρία & `/telemetry/heartbeat`.
- `pca9685_ros_node.py`: Ακούει `/hardware/esc_pwm_us` (από `src2/hardware/pwm_mixer_node.py`) και οδηγεί το PCA9685 με ασφαλές arming (`1500 us` neutral) & kill switch.
- `sensors/ina226_node.py`: INA226 + FL-2 50A shunt -> `/power/voltage`, `/power/current`.
- `sensors/ds18b20_node.py`: DS18B20 αδιάβροχοι αισθητήρες θερμοκρασίας (αναφέρεται στο `src2/config/bringup.launch.py`).
- `sensors/bme280_node.py`: BME280 εσωτερική θερμοκρασία, υγρασία & πίεση.
- `sensors/leak_sensor_node.py`: Gravity Non-contact Water/Liquid Level sensor -> ειδοποίηση διαρροής.
- `sensors/ultrasonic_node.py`: JSN-SR04T αδιάβροχος υπερηχητικός αισθητήρας απόστασης στον αέρα.
- `sensors/gps_imu_config/`: Ρυθμίσεις για NEO-M8N GPS (`/gps/fix`) και Fermion BNO055 9-axis IMU (`/imu/data`).
