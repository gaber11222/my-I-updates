# my I 5.3.3 — diagnostics patch

- Corrects the diagnostics module's import of Python's module-discovery helper. The status now correctly reports that fasthamer is installed and, separately, whether per-user hand calibration exists.
- Keeps the eye+hand hybrid controller, 12-cell gaze selection, palm-local index mapping and live gain slider, 3D pinch confirmation, drag mode, and the updater-feed migration introduced in 5.3.2.
- No calibration file is removed or rewritten. The hand calibration wizard still needs genuine touch and false-overlap samples from the user.
