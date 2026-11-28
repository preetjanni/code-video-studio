#!/usr/bin/env bash
# doctor.sh — capability detection. Prints the machine's tier and REFUSES
# to promise what the machine cannot do. Run before setup, and re-run
# whenever a step fails with a "missing tool" error.
# Usage: bash scripts/doctor.sh
set -u
ok=0; warn=0
have() { command -v "$1" >/dev/null 2>&1; }
check() { if have "$1"; then echo "  OK   $1  ($2)"; else echo "  MISS $1  ($2)"; ok=1; fi; }
ver() { have "$1" && "$1" --version 2>/dev/null | head -1 || true; }

echo "== code-video-studio doctor =="
echo "-- required --"
check bash "shell"
check node "JS runtime (>=18)"
check ffmpeg "encode/mux/mix"
check ffprobe "durations/probe"
check python3 "Termux path, captions, QA (>=3.10)"
echo "-- versions --"
ver node; ver python3; ver ffmpeg | head -1
echo "-- environment --"
if [ -n "${TERMUX_VERSION:-}" ] || [ "$(uname -o 2>/dev/null)" = Android ]; then
  echo "  tier: TERMUX (phone) — Remotion NOT available; Node-canvas / MoviePy path"
  TIER=termux
else
  echo "  tier: PC — Remotion path available if Chrome/Playwright installs"
  TIER=pc
fi
echo "-- optional --"
have npx && echo "  OK   npx" || echo "  MISS npx (Remotion render needs it)"
have edge-tts && echo "  OK   edge-tts (zero-key TTS fallback)" || echo "  MISS edge-tts (pip install edge-tts)"
have piper && echo "  OK   piper (offline TTS)" || echo "  MISS piper (offline TTS unavailable)"
have rhubarb && echo "  OK   rhubarb (lip-sync visemes)" || echo "  MISS rhubarb (lip-sync falls back to amplitude mouth)"
python3 -c "import faster_whisper" 2>/dev/null && echo "  OK   faster-whisper (word captions)" || echo "  MISS faster-whisper (pip install faster-whisper; captions fall back to phrase timing)"
python3 -c "import moviepy" 2>/dev/null && echo "  OK   moviepy (Termux compositor)" || echo "  MISS moviepy (Termux render falls back to ffmpeg frame assembly)"
python3 -c "import PIL" 2>/dev/null && echo "  OK   pillow" || echo "  MISS pillow"
echo "-- fonts --"
fc-list 2>/dev/null | grep -qi "Noto Sans Devanagari" && echo "  OK   Noto Sans Devanagari (system)" || echo "  MISS Noto Sans Devanagari in system fonts — bundle assets/fonts/ (see assets/fonts.md)"
echo "-- disk --"
df -h . | tail -1 | awk '{print "  free: "$4" on "$6}'
echo "-- keys (presence only, never print values) --"
for k in AZURE_SPEECH_KEY GOOGLE_TTS_KEY GEMINI_API_KEY YOUTUBE_API_KEY; do
  if [ -n "${!k:-}" ]; then echo "  OK   $k set"; else echo "  MISS $k (that ladder rung is skipped)"; fi
done
if [ -f .env ]; then echo "  note: .env found (keys loaded from it by run.sh)"; fi
echo "-- verdict --"
if [ "$ok" = 1 ]; then echo "BLOCKED: install the MISS items above, then re-run."; exit 1; fi
echo "READY ($TIER tier). Renderer choice is made by setup.sh."
