# my I 5.3.2 — update-feed cache fix

- Changes the default updater feed to GitHub's direct raw route at /raw/refs/heads/main/manifest.json. The previous raw.githubusercontent.com branch URL was observed returning a stale manifest after release publication.
- Retains the 5.3.1 live hand-sensitivity update and explicit fasthamer/fasthands self-test checks.
- The eye-selected 4×3 grid, nearest-point transition, calibrated 3D thumb-middle contact gate, and unclipped drag remain unchanged.

The application still uses its normal in-app updater. User calibrations and preferences remain in ~/.myi and are not replaced.
