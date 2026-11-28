# my I 5.2.0 — eye-led cursor and fixed-gaze head-pose calibration

- Removed head-motion-driven pointer displacement from the FineHead path.
- Head pose remains contextual information in the joint eye/head estimator; the iris signal is never faded merely because the head moves.
- Added five fixed-screen-target head-pose calibration phases. Keep gaze on each fixed target while slowly varying head pose; one-second groups help train/check the mapping across poses.
- Source fusion is decoupled from the optional heavy PTGaze networks and only activates after a qualifying multi-pose calibration.
- A source receives cursor weight only when its grouped held-out calibration error beats the base model by at least 10%.
- Existing 1.25-second accessibility magnet and blink-click behavior are retained.
- ST-Gaze and EyeTheia were downloaded and their pretrained weights loaded/tested on Apple MPS, but are not enabled in the cursor path yet: camera-specific crop/coordinate adapters and real user validation remain necessary. EyeTheia is GPL-3.0 and remains outside the core distribution.
- LightGazeNet's official runnable implementation and EMC-Gaze's verified official weights were not publicly available at integration time; they are not represented as integrated.
