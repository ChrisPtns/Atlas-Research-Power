# Atlas Research Power — Project Aqua Software

Αποθετήριο λογισμικού του αυτόνομου σκάφους **Project Aqua** (στόχος: δοκιμή Μαΐου στο νερό).

> **Σημαντικό:** Ο φάκελος [`src2/`](src2/) περιέχει τον βασικό πυρήνα (`state_machine_node.py`, `path_planner_node.py`, `pwm_mixer_node.py`, `bringup.launch.py`) και μένει σταθερός. Όλα τα νέα υποσυστήματα αναπτύσσονται στους αντίστοιχους φακέλους δίπλα στο `src2/` και επικοινωνούν μέσω των ROS 2 topics.

---

## Δομή Repository

```text
Atlas-Research-Power/
├── src2/                 # Πυρήνας ROS 2 (state machine, ALOS path planner, PWM mixer)
├── perception/           # Κάμερα (RPi Cam v3), YOLOv8/v11, OpenCV HSV backup
├── comms_safety/         # LoRa (E22-900T30D-V2), PCA9685, αισθητήρες (INA226, DS18B20, BME280, Leak, Ultrasonic, GPS/IMU)
├── avoidance_gnc/        # Local obstacle avoidance & EKF config (robot_localization)
├── ground_station/       # Σταθμός εδάφους: LoRa parser, GCS Dashboard, Manual override
├── tools/                # Pre-flight check & rosbag2 recording/replay
└── tests/                # Unit tests (τρέχουν αυτόματα σε κάθε Pull Request)
```

---

## Βασικά ROS 2 Topic Contracts (`src2/`)
- **Είσοδοι προς `src2`:** `/gps/fix`, `/imu/data`, `/power/voltage`, `/sonar/depth`, `/safety/kill_switch`, `/telemetry/heartbeat`, `/gcs/mode_request`, `/cmd_vel/manual`, `/cmd_vel/auto`, `/mission/waypoints_enu`
- **Έξοδοι από `src2`:** `/vessel/state`, `/cmd_vel/out`, `/hardware/esc_pwm_us`

---

## Έλεγχος & Tests
```bash
python -m compileall -q src2 perception comms_safety avoidance_gnc ground_station tools tests
python -m unittest discover -s tests -v
```
Δείτε το [CONTRIBUTING.md](CONTRIBUTING.md) για τους κανόνες Git της ομάδας.
