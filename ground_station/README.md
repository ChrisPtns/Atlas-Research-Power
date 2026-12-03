# Ground Control Station (GCS)

Λογισμικό σταθμού εδάφους (τρέχει στο laptop της στεριάς).

## Αρχεία
- `lora_receiver.py`: Λήψη & parsing πακέτων τηλεμετρίας από το E22-900T30D-V2 (ή Wi-Fi/4G).
- `gcs_dashboard.py`: Dashboard με χάρτη + waypoints, τεχνητό ορίζοντα, μπαταρία/θερμοκρασίες/leak alert, ταχύτητα, video/YOLO boxes & FPS.
- `manual_control.py`: Joystick / Keyboard manual override -> `/cmd_vel/manual` & `/gcs/mode_request`.
