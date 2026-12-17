#!/usr/bin/env bash
# One-time setup (Linux / proot Ubuntu). Free tools and models only.
set -e
cd "$(dirname "$0")/.."
M="${CVS_MODELS:-$HOME/.cache/cvs}"; mkdir -p "$M"
command -v ffmpeg >/dev/null || { echo "install ffmpeg first"; exit 1; }
fc-list 2>/dev/null | grep -qi devanagari || { echo "install a Devanagari font: apt-get install fonts-noto-core"; exit 1; }
pip install -q kokoro-onnx soundfile numpy --break-system-packages
[ -d node_modules/@napi-rs/canvas ] || npm i -q --no-save @napi-rs/canvas
U=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -s "$M/$f" ] || { curl -fsSL "$U/$f" -o "$M/$f.part" && mv "$M/$f.part" "$M/$f"; }; done
echo "setup ok"
