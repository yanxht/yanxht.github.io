#!/usr/bin/env bash
# Capture real desktop and mobile screenshots of the built site.
#
# The editor's built-in browser cannot be resized reliably, so this uses headless
# Chrome at fixed viewport sizes. Run it after every build, then LOOK at the PNGs.
#
#   ./_audit/shots.sh /tmp/site-build /tmp/site-shots
#
set -euo pipefail

site="${1:-/tmp/site-build}"
out="${2:-/tmp/site-shots}"
port="${PORT:-4399}"
chrome="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

[ -d "$site" ] || { echo "no built site at $site (run jekyll build first)"; exit 1; }
[ -x "$chrome" ] || { echo "Google Chrome not found at $chrome"; exit 1; }

mkdir -p "$out"
python3 -m http.server "$port" --directory "$site" >/dev/null 2>&1 &
server=$!
trap 'kill "$server" 2>/dev/null || true' EXIT
sleep 1

pages=(/ /about/ /portfolio/ /cv/ /cv-chinese/ /research/aegis/)
for p in "${pages[@]}"; do
  name=$(echo "$p" | tr '/' '_' | sed 's/^_//; s/_$//')
  [ -z "$name" ] && name=home
  "$chrome" --headless=new --disable-gpu --hide-scrollbars \
    --force-device-scale-factor=1 --window-size=1440,1700 \
    --virtual-time-budget=4000 \
    --screenshot="$out/$name-desktop.png" "http://127.0.0.1:$port$p" >/dev/null 2>&1
  "$chrome" --headless=new --disable-gpu --hide-scrollbars \
    --force-device-scale-factor=2 --window-size=500,1800 \
    --virtual-time-budget=4000 \
    --screenshot="$out/$name-mobile.png" "http://127.0.0.1:$port$p" >/dev/null 2>&1
  echo "captured $name"
done

ls -1 "$out"
