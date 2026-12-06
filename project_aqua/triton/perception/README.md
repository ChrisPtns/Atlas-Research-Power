# Perception & Computer Vision

Υποσύστημα κάμερας και ανίχνευσης αντικειμένων για τη δοκιμή του Μαΐου.

## Αρχεία
- `camera_node.py`: ROS 2 camera pipeline (V4L2 / USB camera, `/camera/image_raw`, `/camera/camera_info`, calibration).
- `yolo_detector_node.py`: YOLOv8/v11 object detection σε πραγματικό χρόνο (σημαδούρες, εμπόδια, FPS).
- `hsv_detector_node.py`: OpenCV HSV color segmentation (backup/συμπληρωματικό του YOLO).

## Topic Contracts
- **Publishes:** `/camera/image_raw` (`sensor_msgs/Image`), `/perception/detections`
