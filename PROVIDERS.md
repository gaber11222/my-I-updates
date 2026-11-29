# my I 5.1 — low-load gaze vision, 3D eye geometry, semantic dwell

my I 5.1 keeps all 5.0 tools, but changes the default runtime so the fanless
MacBook Air is not asked to run MediaPipe plus three PyTorch networks at 60fps.

## Default gaze sources

- **MediaPipe landmarks** — one face/iris detection pass, requested at 20fps.
- **BlazeGaze Core ML** — compact pretrained eye-patch network, loaded on Apple
  Core ML with CPU + Neural Engine preferred. The 128x512 RGB eye patch is
  inferred at up to 15fps; model output is calibrated per person with the same
  screen-target set. The Core ML bridge is installed into the app's Python
  environment only if missing. No TensorFlow or PyTorch is required for this
  source. The source-to-screen calibrator uses a Gaussian RBF residual only
  when grouped held-out validation beats the quadratic baseline; otherwise it
  keeps the simpler polynomial mapping.
- **3D eyeball geometry** — PnP head reconstruction, iris-ray/eyeball-sphere
  intersection and a gaze-ray intersection with the camera/screen plane.
  This is an approximate webcam model; the 1.2cm eyeball radius and 6mm recess
  are starting geometry, and the per-person calibration learns the screen map.
- Every screen-point source is trained as its own member and is only fused
  when enough held-out calibration groups exist. The per-user measured error
  determines its weight. A poor source can be given very low weight.

## Power and latency

- Camera capture and tracking loop target 20fps (camera is requested at 20fps).
- BlazeGaze is rate limited to 15 inferences per second and warmed in a
  background thread. The Core ML provider prefers CPU + Apple Neural Engine.
- The three-network ETH-XGaze / MPIIGaze / MPIIFaceGaze PyTorch stack is still
  included as an optional advanced mode, but is off by default and rate-limited
  to 8fps when enabled.
- Hand gestures are processed every 2 frames (about 10Hz at a 20fps loop).

These are software load reductions, not a guarantee of an exact chassis
temperature; ambient temperature, other apps, battery charging, camera, and
macOS thermal control still matter.

## Dwell and clicking

- The old automatic dwell-click path is disabled. A completed progress ring
  never calls mouse.click().
- When the gaze is stable near an accessibility target, the ring progresses
  over 1.25 seconds and the magnet snaps to the nearest button/link/icon.
- Moving gaze outside the target releases the lock after a short 0.12 second
  hysteresis and returns the pointer to raw gaze.
- Intentional eyelid gestures are separate: quick natural blinks are ignored;
  one deliberate bilateral closure of about 0.24–0.78 seconds is a left click.
  A single-eye closure in the same window triggers the corresponding click;
  a bilateral closure held for at least 1.05 seconds toggles drag.

## Calibration

Run a fresh long calibration after upgrading so the external:blazegaze and
external:geometry3d members can be trained from the same targets. The app
retains the previous calibration until the new one is saved. Then run the
45-point validation test; compare the base, BlazeGaze, geometry and fused
source errors. Do not assume every source improves every camera/user.

The model output is a gaze point estimate, not semantic understanding of page
content. Accessibility tree targets are used for the magnetic snap; the gaze
models do not read arbitrary screen text.

## Optional advanced sources

- PTGaze (ETH-XGaze, MPIIGaze, MPIIFaceGaze), WebEyeTrack/TensorFlow, Beam SDK,
  and the localhost provider bridge remain present and can be enabled in
  Settings. They are off by default where they add extra power use or require
  separate proprietary packages.
# my I 5.3 — eye + hand shared pointer

The new control path is deliberately separate from the eye-only cursor path:

1. The calibrated eye-gaze point selects one of 12 equal screen cells (4 columns × 3 rows). A short 110 ms stable-cell gate avoids accidental transitions. When gaze enters an adjacent cell, the pointer is clamped to the nearest point inside the new cell; it does not jump to the new cell centre.
2. The index fingertip moves the cursor inside the active cell. Motion is represented in a palm-local 3D coordinate frame and normalized by palm width, so the forearm does not have to travel across the camera image. Per-user five-pose calibration fits a coupled 3D-to-2D map. The Settings sensitivity slider scales the learned movement range.
3. Thumb–middle contact is estimated from the reconstructed 3D hand mesh and 3D fingertip positions. The user-specific pinch calibration includes both genuine physical touch samples and a deliberate 2D visual-overlap-with-depth-separation negative set. Projected 2D overlap alone cannot trigger the press. A confirmed press sends mouse-down; movement while held removes the 12-cell limit (drag); release sends mouse-up and restores the gaze-selected cell.
4. Tracking loss, pause, stop, and application exit release any held mouse button. On reacquisition, the finger map re-anchors to the current cursor to avoid a jump.

## 3D hand model and device budget

- The 3D hand path uses fasthamer (HaMeR hand mesh recovery converted to Core ML) plus fasthands on Apple Core ML. Its runtime model uses CPU + Neural Engine as preferred compute units; one-hand inference is performed on a 640-pixel-wide mirrored crop.
- The upstream code is MIT-licensed. SOMA-X hand assets are Apache-2.0. The HaMeR-derived checkpoint has its own upstream model/dataset terms; the application does not bundle, mirror, or redistribute the downloaded model package. First-time setup downloads and caches the required assets under ~/.cache/fasthamer. These assets are not part of the small application update ZIP.
- On the connected M1 MacBook Air, first Core ML model compilation took 24 seconds and model loading took 28.8 seconds in the isolated test environment. A real camera test with a visible hand measured 27.5 ms median and 44.6 ms p90 per HaMeR/SOMA inference (15 frames, one hand detected on all 15). In the app's normal Python environment, after compilation, hand-detector-only frames with no hand took 2.2 ms median. Face + hand-detector processing without a hand in frame measured 33.5 ms median (30 frames). The combined benchmark did not contain a visible hand, so it is not a full end-to-end hand-in-motion latency result.
- These figures are measurements on one M1 / macOS 15.3.2, not a guarantee for every Mac or every camera. The 3D hand model has not yet been tuned against this user's completed touch/false-overlap calibration; the wizard must be completed before the hybrid controller can start.

## First-use calibration

Use **معايرة اليد والتحكم بالنقر** from the main window. Follow five small index-tip poses (centre, left, right, up, down), then hold a genuine thumb-to-middle touch, then create a visible 2D overlap while keeping the two fingertips separated in depth. The calibration is rejected if the 3D contact and false-overlap samples cannot be separated reliably. No mouse control is active during this wizard.

After calibration, press Start. The transparent 4×3 overlay shows the current gaze-selected cell and the cursor. While dragging, the grid remains visible but no longer constrains the pointer. Adjust **حساسية حركة السبابة داخل المربع** in Settings to fit comfortable fingertip movement.

## 5.3.1 patch

- The hand sensitivity setting now applies to an already-running controller immediately when Settings are saved; it scales the learned index-finger map without requiring recalibration or restart.
- The self-test explicitly checks that the 3D hand runtime (fasthamer and fasthands) is importable when hybrid mode is enabled, and reports whether the large HaMeR/SOMA-X cache is already present or will be downloaded on first hand calibration.

## 5.3.2 patch

- The default update-feed URL now uses GitHub's direct raw route (refs/heads/main) rather than the raw.githubusercontent.com branch URL. The old branch URL was observed serving a stale cached manifest after a release; the new route was verified to serve the current manifest and download the release ZIP through the existing in-app updater.

## 5.3.3 patch

- Fixed diagnostics importing Python's module-discovery helper. The diagnostic view now correctly distinguishes an installed fasthamer runtime from a missing hand calibration, instead of reporting a false importlib error.

## 5.3.3 update-feed path

- The app's updater now reads the moving feed.json path. This is a new file path rather than the previously cached manifest.json, while keeping the standard GitHub branch URL and in-app updater semantics. It is also covered by the 5.3.2 migration rule and will be retained after bootstrap.