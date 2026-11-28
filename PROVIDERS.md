# my I 5.2 provider notes

## Eye-led cursor and head pose

Head pose is context for the joint gaze estimator, never a separate pointer
command. The old FineHead mode and head-dominant blend are disabled.
Complete long calibration's fixed-target head-pose phase: keep your eyes on
one dot while gently moving your head left/right/up/down. This gives the model
observations of the same screen point under different head poses.

Lightweight source fusion is separate from the optional heavy PTGaze stack.
It activates only after a sufficiently varied multi-pose calibration, and a
source must beat the base model's grouped held-out error by at least 10%.
This rejects models that load successfully but make the actual cursor worse.

## Research model status

- ST-Gaze: official model weights downloaded and state dict verified on Apple
  MPS. Not wired into the live cursor yet; its sequence input and screen
  coordinate mapping need camera-specific validation.
- EyeTheia: official baseline weights loaded and tested on Apple MPS. Kept
  outside the core package because it is GPL-3.0; a separate compliant
  sidecar and full live validation would be needed.
- LightGazeNet: no verified runnable official implementation/weights were
  available during this release.
- EMC-Gaze: paper-level implementation could not be verified as a runnable
  public model package.
