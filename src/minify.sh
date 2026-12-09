#!/bin/sh
# minify.sh — يبني app.min.js و app.min.css من المصادر (build.py بيستخدمهم لو موجودين)
# الأدوات في /downloads/weg/tools-min/node_modules (terser + csso) — لو مش موجودة بينزّلها.
set -e
cd "$(dirname "$0")"
TOOLS=/downloads/weg/tools-min
if [ ! -x "$TOOLS/node_modules/.bin/terser" ] || [ ! -d "$TOOLS/node_modules/csso" ]; then
  mkdir -p "$TOOLS" && (cd "$TOOLS" && npm install --silent terser csso >/dev/null 2>&1) || true
fi
TERSER="$TOOLS/node_modules/.bin/terser"
[ -x "$TERSER" ] || TERSER=$(command -v terser)
"$TERSER" app.js -c passes=2 -m --comments false -o app.min.js
node mincss.js
ls -l app.js app.min.js app.css app.min.css | awk '{print $5, $9}'
