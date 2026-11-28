#!/usr/bin/env python3
"""beat_sync.py — detect music beats (onsets) from work/music.wav (or a licensed
track) and write work/beats.json. With --apply, scene cut times in
work/timeline.json are nudged to the nearest beat (max 0.25 s shift) so cuts
land on the music. Pure stdlib (wave + math) — no librosa needed.
Usage: python3 scripts/beat_sync.py [audio.wav] [--apply]
"""
import json
import math
import struct
import subprocess
import sys
import wave
from pathlib import Path

AUDIO = Path(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].endswith((".wav", ".mp3")) else Path("work/music.wav")
APPLY = "--apply" in sys.argv


def to_wav(src):
    if src.suffix == ".wav":
        return src
    out = Path("work/_beat_src.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-ar", "22050", "-ac", "1", str(out)], check=True)
    return out


def beats_from_wav(path):
    with wave.open(str(path)) as w:
        n, sr = w.getnframes(), w.getframerate()
        raw = w.readframes(n)
    samples = struct.unpack(f"<{n}h", raw)
    win = int(sr * 0.01)  # 10 ms windows
    energy = []
    for i in range(0, len(samples) - win, win):
        seg = samples[i:i + win]
        energy.append(sum(s * s for s in seg) / win)
    # Peak-pick: energy > 1.6x the rolling median, min 0.25 s apart.
    beats = []
    last = -1.0
    for i, e in enumerate(energy):
        lo, hi = max(0, i - 50), min(len(energy), i + 50)
        med = sorted(energy[lo:hi])[len(energy[lo:hi]) // 2] or 1
        t = i * 0.01
        if e > 1.6 * med and t - last > 0.25:
            beats.append(round(t, 3))
            last = t
    return beats


def main():
    if not AUDIO.exists():
        print(f"beat_sync: {AUDIO} missing — run mix/synth first (or pass a track path)")
        return 1
    src = to_wav(AUDIO)
    beats = beats_from_wav(src)
    Path("work").mkdir(exist_ok=True)
    Path("work/beats.json").write_text(json.dumps({"beats": beats, "source": str(AUDIO)}, indent=1), encoding="utf-8")
    print(f"beat_sync: {len(beats)} beats from {AUDIO} -> work/beats.json")
    if APPLY:
        tl_path = Path("work/timeline.json")
        if not tl_path.exists():
            print("beat_sync: no timeline to apply to")
            return 0
        tl = json.loads(tl_path.read_text(encoding="utf-8"))
        moved = 0
        for s in tl["scenes"][1:]:
            nearest = min(beats, key=lambda b: abs(b - s["t0"]), default=None)
            if nearest is not None and abs(nearest - s["t0"]) <= 0.25:
                shift = nearest - s["t0"]
                s["t0"] = nearest
                for p in s["phr"]:
                    p["t0"] += shift
                    p["t1"] += shift
                moved += 1
        tl_path.write_text(json.dumps(tl, indent=1), encoding="utf-8")
        print(f"beat_sync: nudged {moved} scene cuts onto beats (max 0.25 s shift)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
