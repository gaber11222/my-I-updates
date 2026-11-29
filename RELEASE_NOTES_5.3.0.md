# my I 5.3.0 — eye + hand hybrid pointer

New hybrid interaction mode:
- The eyes select one of 12 equal screen cells (4 × 3). Cell changes are confirmed over a short stable-gaze interval. The cursor crosses into the neighbouring cell at the nearest point, not its centre.
- The index fingertip controls the cursor within the selected cell using a five-pose, per-user palm-local 3D calibration. Small fingertip motion is amplified; sensitivity can be adjusted in Settings.
- A calibrated thumb–middle fingertip contact is required for mouse-down. Calibration gathers actual physical touch examples and deliberate 2D-overlap / 3D-separated examples. 2D visual overlap alone is not sufficient.
- Holding the press while moving the index finger releases the cell bounds for drag. Releasing restores the gaze-selected cell.
- Hand tracking loss, pause and app exit release any held mouse button. Reacquisition re-anchors to prevent pointer jumps.

The 3D hand path uses fasthamer / HaMeR on Core ML with SOMA-X hand assets. Model assets are downloaded to the local cache on first setup and are not bundled in the updater ZIP.

Important: after updating, complete the separate hand calibration wizard before starting hybrid control. This release passed synthetic state-machine tests and camera/model integration checks on one M1 MacBook Air; individual touch and false-overlap thresholds still require the user's own calibration and live validation.

Previous eye calibration and saved data are retained. Updating does not uninstall the app or replace user data.
