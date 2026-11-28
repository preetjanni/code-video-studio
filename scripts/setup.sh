#!/usr/bin/env bash
# setup.sh — install deps, pick the renderer, write work/renderer.
# Run once per video project (after doctor.sh passes).
# PC: Remotion. Termux/phone: Node-canvas (or MoviePy, see render_termux.py).
set -e
cd "$(dirname "$0")/.."
mkdir -p work/seg out src
[ -f package.json ] || npm init -y >/dev/null
npm pkg set type=module >/dev/null 2>&1 || true
command -v ffmpeg >/dev/null && command -v ffprobe >/dev/null || { echo "need ffmpeg + ffprobe (see doctor.sh)"; exit 1; }
if [ -n "${TERMUX_VERSION:-}" ] || [ "$(uname -o 2>/dev/null)" = Android ]; then
  echo "termux tier: installing @napi-rs/canvas (Node renderer) ..."
  npm i @napi-rs/canvas || { echo "canvas failed — try: proot-distro install ubuntu, then rerun inside it"; exit 1; }
  echo node > work/renderer
else
  echo "pc tier: installing Remotion 4.x + canvas ..."
  npm i remotion@4 @remotion/cli@4 react react-dom @napi-rs/canvas || { echo "remotion install failed — falling back to node renderer"; npm i @napi-rs/canvas; echo node > work/renderer; }
  [ -f work/renderer ] || echo remotion > work/renderer
fi
# Optional: official Remotion agent skills (do not duplicate their rules)
if [ "$(cat work/renderer)" = remotion ] && command -v npx >/dev/null; then
  echo "tip: inside the Remotion project run: npx remotion skills add"
fi
echo "renderer=$(cat work/renderer) node=$(node -v) ffmpeg=$(ffmpeg -version | head -1 | awk '{print $3}')"
