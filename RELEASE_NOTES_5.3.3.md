# my I 5.3.3 — diagnostics and updater-feed path

- Fixes diagnostics module discovery so fasthamer runtime availability is reported independently from the missing per-user hand calibration.
- Switches the default in-app updater feed to the new feed.json path on the moving main branch. This avoids the stale cached response associated with the earlier manifest.json path.
- Keeps 5.3.2 migration behavior: old raw and temporary commit-pinned URLs are migrated to the stable branch feed while all other user preferences are preserved.
- Retains the hybrid eye+hand controller, 12-cell gaze selection, nearest-point cell entry, palm-local index movement, per-user 3D contact calibration, and full-screen drag.
