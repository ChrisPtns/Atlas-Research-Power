# Avoidance & GNC Extras

Συμπληρωματικοί αλγόριθμοι πλοήγησης που συνεργάζονται με το `src2/autonomy/` χωρίς να το τροποποιούν.

## Αρχεία
- `obstacle_avoidance.py`: Local planner που συνδυάζει detections κάμερας (YOLO/HSV) & ultrasonic με το `/cmd_vel/auto`.
- `ekf_config/`: Ρυθμίσεις `robot_localization` (EKF) για συγχώνευση `/gps/fix` + `/imu/data`.
