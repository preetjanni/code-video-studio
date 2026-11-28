#!/usr/bin/env python3
"""reverse_engineer.py — reverse-engineer mode (section 21): any video in,
shot-by-shot breakdown + remake plan out. Same job as the rea-video tool, done
here with ffmpeg only (no extra dependency).
Usage: python3 scripts/reverse_engineer.py <video.mp4> [--threshold 0.4]
Writes: <video>_breakdown/VIDEO.md (shots, timestamps, thumbnails, remake plan)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

VIDEO = Path(sys.argv[1])
TH = sys.argv[sys.argv.index("--threshold") + 1] if "--threshold" in sys.argv else "0.4"


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def main():
    if not VIDEO.exists():
        print(f"reverse_engineer: {VIDEO} not found")
        return 1
    out = VIDEO.parent / (VIDEO.stem + "_breakdown")
    out.mkdir(parents=True, exist_ok=True)
    probe = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                 "-show_entries", "stream=width,height,r_frame_rate", "-of", "json", str(VIDEO)])
    meta = json.loads(probe.stdout or "{}")
    dur = float(meta.get("format", {}).get("duration", 0))
    # Scene-change detection -> shot boundaries.
    r = run(["ffmpeg", "-i", str(VIDEO), "-vf", f"select='gt(scene,{TH})',showinfo", "-f", "null", "-"])
    times = [0.0]
    for m in re.finditer(r"pts_time:([\d.]+)", r.stderr):
        t = float(m.group(1))
        if t - times[-1] > 0.5:
            times.append(t)
    times.append(dur)
    shots = []
    for i in range(len(times) - 1):
        t0, t1 = times[i], times[i + 1]
        mid = (t0 + t1) / 2
        thumb = out / f"shot-{i + 1:02d}.jpg"
        run(["ffmpeg", "-y", "-v", "error", "-ss", f"{mid:.2f}", "-i", str(VIDEO),
             "-frames:v", "1", "-vf", "scale=640:-1", str(thumb)])
        shots.append({"n": i + 1, "t0": round(t0, 2), "t1": round(t1, 2),
                      "dur": round(t1 - t0, 2), "thumb": thumb.name})
    # Audio loudness per shot (rough mood proxy).
    md = ["# Reverse-engineered breakdown", "", f"- source: `{VIDEO.name}`  duration: {dur:.1f}s  shots: {len(shots)}", "",
          "## Shots", ""]
    for s in shots:
        md.append(f"### Shot {s['n']} — {s['t0']:.1f}s → {s['t1']:.1f}s ({s['dur']:.1f}s)")
        md.append(f"![shot {s['n']}]({s['thumb']})")
        md.append("- set/mood/camera: _fill in from the thumbnail_")
        md.append("")
    md += ["## Remake plan (edit this into templates/scene-manifest.json)",
           "1. Copy the shot list above into the manifest (one scene per shot).",
           "2. Write the script to match each shot's duration (4–7 s per segment).",
           "3. Lock character sheets from the thumbnails (palette from the dominant colours).",
           "4. Rebuild with this skill: `bash scripts/run.sh all`.",
           "", "## What this does NOT do",
           "- It does not copy the original video, audio, or music. Rebuild the IDEA in your own art and voice.",
           "- Shot detection is approximate (threshold " + TH + "); merge/split shots by eye."]
    (out / "VIDEO.md").write_text("\n".join(md), encoding="utf-8")
    (out / "shots.json").write_text(json.dumps(shots, indent=1), encoding="utf-8")
    print(f"reverse_engineer: {len(shots)} shots -> {out}/VIDEO.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
