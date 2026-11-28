#!/usr/bin/env bash
# ci/smoke-test.sh — end-to-end smoke test: 5-second sample at FHD 60.
# Builds a tiny project from the Sher-Chuha example (first scene only),
# runs voice (test tone fixture if no TTS key works) -> syn -> render -> mix
# -> check, and FAILS on any error. The 5-second length is a CI-only draft
# length; the quality floor (FHD 60) still applies to the sample.
# Usage: bash ci/smoke-test.sh
set -e
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
WORK="$(mktemp -d)"
echo "smoke test in $WORK"
mkdir -p "$WORK/work" "$WORK/out" "$WORK/src" "$WORK/scripts"
cp scripts/*.mjs scripts/*.py scripts/*.sh "$WORK/scripts/" 2>/dev/null || true
cp src/art.js src/index.jsx src/Root.jsx "$WORK/src/"
cp -r templates "$WORK/" 2>/dev/null || true
# render_node.mjs needs @napi-rs/canvas — link the repo's install into the temp dir.
if [ -d "$ROOT/node_modules" ]; then ln -s "$ROOT/node_modules" "$WORK/node_modules"; fi
# Tiny project: 1 scene, 1 segment, 5 seconds of voice.
cat > "$WORK/script.json" <<'JSON'
{"title":"smoke test","lang":"hi","quality":"fhd60","fps":60,
 "scenes":[{"set":"day","mood":0.5,"camera":"static","transition":"cut",
   "segs":[{"ph":[["नमस्ते, यह एक जाँच है।","speak"]]}]}]}
JSON
cp templates/project.json "$WORK/project.json"
cd "$WORK"
# Voice: try the real ladder first (needs a key); fall back to a clearly
# labelled TEST TONE fixture (not a voice) so the pipeline still runs.
if ! (node scripts/tts.mjs >/tmp/smoke-tts.log 2>&1); then
  echo "smoke: no TTS key worked — using a TEST TONE fixture (labelled, not a voice)"
  mkdir -p work/seg
  ffmpeg -y -v error -f lavfi -i "sine=frequency=440:duration=2.5" -ar 44100 -ac 1 work/seg/01.wav
  echo "TEST-TONE-FIXTURE (not a real voice)" > work/voice_used.txt
fi
node scripts/sync.mjs
node scripts/render_node.mjs
node scripts/mix.mjs
node scripts/check.mjs
python3 scripts/qa.py
echo "SMOKE TEST PASS — out/final.mp4 + work/qa-report.md in $WORK"
ls -la out/final.mp4
