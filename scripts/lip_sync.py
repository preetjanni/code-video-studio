#!/usr/bin/env python3
"""lip_sync.py — lip sync (section 21).
Best path: Rhubarb Lip Sync (MIT) — if `rhubarb` is installed, generate real
visemes (15 mouth shapes) from the voice track.
Fallback (always works): amplitude-based mouth openness — RMS energy per video
frame from work/voice_full.wav -> work/visemes.json (mouth 0.0-1.0 per frame).
src/art.js reads work/visemes.json when present and moves the mouth by it.
Usage: python3 scripts/lip_sync.py [--rhubarb]
"""
import json
import math
import struct
import subprocess
import sys
import wave
from pathlib import Path

VOICE = Path("work/voice_full.wav")
TL = Path("work/timeline.json")


def amplitude_visemes():
    with wave.open(str(VOICE)) as w:
        n, sr, ch = w.getnframes(), w.getframerate(), w.getnchannels()
        raw = w.readframes(n)
    fmt = f"<{n * ch}h"
    samples = struct.unpack(fmt, raw)
    if ch > 1:
        samples = samples[::ch]
    fps = 30
    try:
        fps = json.loads(TL.read_text(encoding="utf-8")).get("fps", 30)
    except Exception:
        pass
    win = max(1, sr // fps)
    frames = []
    for i in range(0, len(samples) - win, win):
        seg = samples[i:i + win]
        rms = math.sqrt(sum(s * s for s in seg) / len(seg)) / 32768.0
        # Smooth + gate: below 0.02 = closed mouth.
        frames.append(round(min(1.0, max(0.0, (rms - 0.02) * 4)), 3))
    return frames


def main():
    if not VOICE.exists():
        print("lip_sync: work/voice_full.wav missing — run voice+syn first")
        return 1
    use_rhubarb = "--rhubarb" in sys.argv
    if use_rhubarb:
        r = subprocess.run(["rhubarb", "-f", "json", "-o", "work/visemes-rhubarb.json",
                            str(VOICE), "-d", "work/rhubarb-dialog.txt"], capture_output=True, text=True)
        if r.returncode == 0:
            print("lip_sync: Rhubarb visemes -> work/visemes-rhubarb.json (15 mouth shapes)")
            return 0
        print(f"lip_sync: rhubarb failed ({r.stderr.strip()[:120]}) — falling back to amplitude")
    frames = amplitude_visemes()
    Path("work").mkdir(exist_ok=True)
    Path("work/visemes.json").write_text(json.dumps({"mode": "amplitude", "fps": 30, "mouth": frames}, indent=1), encoding="utf-8")
    print(f"lip_sync: amplitude mouth track ({len(frames)} frames) -> work/visemes.json")
    print("  (Install Rhubarb for true 15-viseme lip sync: https://github.com/DanielSWolf/rhubarb-lip-sync)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
