#!/usr/bin/env python3
"""publish.py <version>  -- one single commit for all v<version> files (one Pages build).

Why: publish.sh pushed 5 commits in ~2s, which made Pages error 4 builds and
sometimes leave the last one stuck in "building". This does one commit.
"""
import base64, json, os, subprocess, sys, urllib.request, urllib.error

V = sys.argv[1]
REPO = "zekom4167-hue/weg"
TOK = open("/home/sandbox/.vault/github-pat-zekom4167-hue-95302b/password").read().strip()
BASE = "/downloads/weg"

FILES = [
    ("index.html", f"{BASE}/index.html"),
    ("sw.js", f"{BASE}/sw.js"),
]
# الـAPK بيترفع بس لو اتبني واتوقّع فعلاً في النسخة دي
_apk = f"{BASE}/apk/Weg-{V}.apk"
if os.path.exists(_apk):
    FILES.append((f"download/Weg-{V}.apk", _apk))
    FILES.append(("download/Weg-latest.apk", _apk))
else:
    print(f"NOTE: no APK for {V} — publishing web only")
FILES.append((f"download/weg-promo-v{V}.mp4", f"{BASE}/vid/weg-promo-v{V}.mp4"))


def api(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(
        "https://api.github.com" + path, data=data, method=method,
        headers={
            "Authorization": "Bearer " + TOK,
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
            "User-Agent": "weg-publish",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        sys.exit(f"{method} {path} -> {e.code}: {e.read().decode()[:400]}")


entries = []
for path, local in FILES:
    blob = api("POST", f"/repos/{REPO}/git/blobs", {
        "content": base64.b64encode(open(local, "rb").read()).decode(),
        "encoding": "base64",
    })
    entries.append({"path": path, "mode": "100644", "type": "blob", "sha": blob["sha"]})
    print(f"blob {path} {blob['sha'][:10]} ({os.path.getsize(local)} B)")

head = api("GET", f"/repos/{REPO}/git/ref/heads/main")["object"]["sha"]
tree = api("POST", f"/repos/{REPO}/git/trees", {"base_tree": api("GET", f"/repos/{REPO}/git/commits/{head}")["tree"]["sha"], "tree": entries})
commit = api("POST", f"/repos/{REPO}/git/commits", {
    "message": f"Weg v{V}: index, sw, apk, latest, promo video",
    "tree": tree["sha"],
    "parents": [head],
})
api("PATCH", f"/repos/{REPO}/git/refs/heads/main", {"sha": commit["sha"], "force": False})
print(f"commit {commit['sha']}")
print("OK")
