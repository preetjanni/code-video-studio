#!/usr/bin/env bash
# run.sh — one-command pipeline: voice -> syn -> render -> mix -> check.
# Skips finished steps by file age. Usage: bash scripts/run.sh [all|voice|syn|render|mix|check|captions|qa|publish]
# Env: CONC (remotion concurrency, default 2), DRAFT=1 (720p draft render).
set -e
cd "$(dirname "$0")/.."
mkdir -p work out
[ -f .env ] && set -a && . ./.env && set +a || true
voice()   { node scripts/tts.mjs; }
syn()     { node scripts/sync.mjs; }
captions(){ python3 scripts/captions.py; }
render()  {
  if [ out/silent.mp4 -nt src/art.js ] && [ out/silent.mp4 -nt work/timeline.json ]; then echo "render: skip (up to date)"; return; fi
  R=$(cat work/renderer 2>/dev/null || echo node)
  if [ "$R" = remotion ]; then
    npx remotion render src/index.jsx Main out/silent.mp4 --codec=h264 --crf=18 --concurrency="${CONC:-2}" \
      || { echo "remotion failed -> node renderer"; node scripts/render_node.mjs; }
  elif [ -n "${TERMUX_VERSION:-}" ] || [ "$(uname -o 2>/dev/null)" = Android ]; then
    python3 scripts/render_termux.py || node scripts/render_node.mjs
  else node scripts/render_node.mjs; fi
}
mix()     { node scripts/mix.mjs; }
check()   { node scripts/check.mjs; python3 scripts/qa.py; }
qa()      { python3 scripts/qa.py; }
publish() { python3 scripts/publish.py; }
case "${1:-all}" in
  all)      voice; syn; render; mix; check ;;
  voice|syn|captions|render|mix|check|qa|publish) "$1" ;;
  *) echo "unknown step: $1 (all|voice|syn|captions|render|mix|check|qa|publish)"; exit 1 ;;
esac
