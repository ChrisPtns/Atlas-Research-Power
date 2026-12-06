"""Repository structure and Python syntax verification tests."""

import compileall
from pathlib import Path
import unittest


REPO_ROOT = Path(__file__).resolve().parent.parent


class TestRepoStructure(unittest.TestCase):
    def test_src2_core_intact(self):
        required_src2 = [
            "src2/autonomy/state_machine_node.py",
            "src2/autonomy/path_planner_node.py",
            "src2/hardware/pwm_mixer_node.py",
            "src2/config/atlas_params.yaml",
            "src2/config/bringup.launch.py",
        ]
        for rel_path in required_src2:
            self.assertTrue((REPO_ROOT / rel_path).is_file(), f"Missing {rel_path}")

    def test_team_directories_exist(self):
        required_dirs = [
            "perception",
            "comms_safety",
            "comms_safety/sensors",
            "comms_safety/sensors/gps_imu_config",
            "firmware_esp32",
            "avoidance_gnc",
            "avoidance_gnc/ekf_config",
            "ground_station",
            "tools",
            "tests",
        ]
        for rel_dir in required_dirs:
            self.assertTrue((REPO_ROOT / rel_dir).is_dir(), f"Missing dir {rel_dir}")

    def test_python_files_compile(self):
        ok = compileall.compile_dir(str(REPO_ROOT), quiet=1)
        self.assertTrue(ok, "One or more Python files failed syntax compilation")


if __name__ == "__main__":
    unittest.main()
