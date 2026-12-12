#!/usr/bin/env bash
# Rebuilds ../logo and ../web. Needs Python 3.9+, Google Chrome (or another renderer
# render_png.py supports) and, on the first run only, network access to install skia-pathops and fonttools.
set -euo pipefail
src=$(cd "$(dirname "$0")" && pwd); out=$(dirname "$src")
work=$(mktemp -d); trap 'rm -rf "$work"' EXIT
[ -x "$src/.venv/bin/python" ] || { python3 -m venv "$src/.venv"; "$src/.venv/bin/pip" install -q skia-pathops fonttools; }
cd "$work"
"$src/.venv/bin/python" -B "$src/build.py" "$src/font/NotoSans-Bold.ttf"
python3 -B "$src/render/export_variants.py" symbol-color.svg --name jtr --title "jekyll-theme-resume logo" \
  --favicon-source symbol-small.svg --icon-bg '#2563EB' --icon-fg '#FFFFFF' --icon-scale 0.74 \
  --only favicon app-icon --web-icons --out-dir icons
for n in color on-dark; do python3 -B "$src/render/render_png.py" horizontal-$n.svg -o horizontal-$n.png --size 1600; done
cp {symbol,horizontal,stacked}-*.svg horizontal-*.png "$out/logo/"
cp icons/{favicon.svg,favicon.ico,favicon-*.png,apple-touch-icon.png,icon-*.png,maskable-512.png,site.webmanifest,head-snippet.html} "$out/web/"
cp icons/jtr-app-icon.svg "$out/web/app-icon.svg"
echo "built into $out"
