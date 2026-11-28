#!/usr/bin/env python3
"""cut_silences.py — find silences in the voice track and write a cut list.
Uses ffmpeg silencedetect. Writes work/cuts.json (list of {start, end} silence
regions >= 0.5 s). The editor (or edit_agent.py) removes them from the timeline.
Usage: python3 scripts/cut_silences.py [--min 0.5] [--db -45]
"""
import json
import re
import subprocess
import sys
from pathlib import Path

VOICE = Path("work/voice_full.wav")
MIN = float(sys.argv[sys.argv.index("--min") + 1]) if "--min" in sys.argv else 0.5
DB = sys.argv[sys.argv.index("--db") + 1] if "--db" in sys.argv else "-45"


def main():
    if not VOICE.exists():
        print("cut_silences: work/voice_full.wav missing — run voice+syn first")
        return 1
    r = subprocess.run(["ffmpeg", "-i", str(VOICE), "-af", f"silencedetect=n={DB}dB:d={MIN}",
                        "-f", "null", "-"], capture_output=True, text=True)
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    cuts = [{"start": round(s, 3), "end": round(e, 3), "duration": round(e - s, 3)}
            for s, e in zip(starts, ends) if e - s >= MIN]
    Path("work").mkdir(exist_ok=True)
    Path("work/cuts.json").write_text(json.dumps({"cuts": cuts, "min_silence_s": MIN, "threshold_db": DB}, indent=1), encoding="utf-8")
    total = sum(c["duration"] for c in cuts)
    print(f"cut_silences: {len(cuts)} silence regions ({total:.1f}s total) -> work/cuts.json")
    if cuts:
        print("  apply with: python3 scripts/edit_agent.py 'remove silences'")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
