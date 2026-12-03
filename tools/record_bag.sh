#!/usr/bin/env bash
# Auto-record core ROS 2 topics for post-mission analysis & replay.
set -euo pipefail

OUT_DIR="${1:-./rosbags}"
mkdir -p "$OUT_DIR"

ros2 bag record -o "$OUT_DIR/aqua_$(date +%Y%m%d_%H%M%S)" \
  /gps/fix /imu/data /power/voltage /sonar/depth \
  /vessel/state /cmd_vel/manual /cmd_vel/auto /cmd_vel/rth /cmd_vel/out \
  /hardware/esc_pwm_us /camera/image_raw
