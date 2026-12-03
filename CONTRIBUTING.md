# Κανόνες Συνεργασίας (6 Άτομα, Μηδέν Conflicts)

1. **Όχι direct push στο `main`:** Κάθε μέλος φτιάχνει το δικό του branch (π.χ. `feat/gcs-dashboard`, `feat/yolo-perception`, `feat/lora-comms`).
2. **Μην πειράζετε ξένους φακέλους:** Δουλεύετε μόνο στον φάκελο που σας έχει ανατεθεί μέσα στο `project_aqua/triton/` (`perception/`, `comms_safety/`, `avoidance_gnc/`, `ground_station/`, `tools/`). Το `project_aqua/triton/src2/` δεν τροποποιείται χωρίς συνεννόηση.
3. **Κρατάτε τα Topic Contracts σταθερά:** Τα ονόματα και οι τύποι των ROS 2 topics του `src2/` μένουν ίδια.
4. **Tests πριν το Pull Request:**
   ```bash
   python -m compileall -q project_aqua/triton
   python -m unittest discover -s project_aqua/triton/tests -v
   ```
5. **Merge Review:** Κάθε PR εγκρίνεται από έναν από τους 2 υπεύθυνους πριν μπει στο `main`.
