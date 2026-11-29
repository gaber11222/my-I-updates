# my I 5.3.1 — hybrid-pointer patch

This patch follows 5.3.0:
- The hand-sensitivity slider now changes the live index-finger gain immediately when Settings are saved. The existing five-pose calibration is retained.
- Self-test now reports the fasthamer 3D hand runtime, fasthands detector, and local HaMeR/SOMA-X cache status. If the packages are missing while hybrid mode is enabled, self-test reports the missing runtime instead of appearing fully ready.
- The 12-cell eye selection, nearest-point cell transition, index-finger movement/clipping, 3D thumb-middle contact gate, and unbounded drag remain unchanged.

Hand calibration is still required before the new control mode can start. The updater keeps the existing eye calibration and user data. No reinstall is required.
