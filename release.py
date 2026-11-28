#!/usr/bin/env python3
"""Build an update release for my I.
usage: release.py <app_dir containing myi/> <version> <repo_dir> [github_user repo]
Writes <repo>/releases/my-I-<version>.zip and <repo>/manifest.json (sha256 included).
Then: cd <repo> && git add -A && git commit -m "v<version>" && git push
"""
import hashlib, json, os, sys, zipfile
app, ver, repo = sys.argv[1:4]
user = sys.argv[4] if len(sys.argv) > 4 else "gaber11222"
name = sys.argv[5] if len(sys.argv) > 5 else "my-I-updates"
os.makedirs(os.path.join(repo, "releases"), exist_ok=True)
zp = os.path.join(repo, "releases", "my-I-%s.zip" % ver)
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    for root, dirs, files in os.walk(os.path.join(app, "myi")):
        dirs[:] = [d for d in dirs if d != "__pycache__"]
        for f in files:
            if f.endswith(".pyc"): continue
            p = os.path.join(root, f)
            z.write(p, os.path.relpath(p, app))
sha = hashlib.sha256(open(zp, "rb").read()).hexdigest()
base = "https://raw.githubusercontent.com/%s/%s/main" % (user, name)
notes = os.environ.get("NOTES_AR", "")
json.dump({"version": ver, "zip_url": base + "/releases/my-I-%s.zip" % ver, "sha256": sha,
           "notes_ar": notes, "min_launcher": "4.0.0"},
          open(os.path.join(repo, "manifest.json"), "w"), ensure_ascii=False, indent=2)
print(ver, sha)
