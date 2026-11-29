# my I 5.2.1 — calibration progress fix

Patch release for 5.2.0:
- Corrected progress calculation during fixed-gaze head-pose calibration. Progress stays monotonic while advancing between its five fixed targets.
- Retains the eye-led cursor path, disables head-driven pointer movement, and keeps multi-pose calibration and quality-gated source fusion.
- Existing user data and previous releases are preserved.
