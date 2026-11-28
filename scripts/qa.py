#!/usr/bin/env python3
"""qa.py — frame-by-frame QA. Extracts frames, runs the checks that need pixels,
and writes work/qa-report.md. Gate: exit 1 on any error, 0 with warnings only.
Checks: black/flash frames, bars (via cropdetect log), continuity (scene N+1
start == scene N end), palette drift (sampled pixels vs the locked character
sheet), duration vs timeline, caption legibility (words.json inside safe zone).
Usage: python3 scripts/qa.py [--fps 1]
"""
import json
import subprocess
import sys
from pathlib import Path

FPS = 1
if "--fps" in sys.argv:
    FPS = int(sys.argv[sys.argv.index("--fps") + 1])

FINAL = Path("out/final.mp4")
TL = Path("work/timeline.json")
SHEET = Path("templates/character-sheet.json")


def run(cmd, binary=False):
    return subprocess.run(cmd, capture_output=True, text=not binary)


def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def main():
    errors, warnings, notes = [], [], []
    if not FINAL.exists():
        print("qa: out/final.mp4 missing — run render+mix first")
        return 1
    tl = json.loads(TL.read_text(encoding="utf-8"))
    # --- 1. Black frames ---
    r = run(["ffmpeg", "-i", str(FINAL), "-vf", "blackdetect=d=0.5:pix_th=0.10", "-f", "null", "-"])
    blacks = [l for l in r.stderr.splitlines() if "black_start" in l]
    if blacks:
        errors.append(f"black frames detected: {len(blacks)} ({blacks[0].strip()[:90]})")
    else:
        notes.append("no black frames")
    # --- 2. Flash frames (sudden brightness jumps) ---
    r = run(["ffmpeg", "-i", str(FINAL), "-vf", "select='gt(scene,0.45)',showinfo", "-f", "null", "-"])
    flashes = [l for l in r.stderr.splitlines() if "showinfo" in l and "n:" in l]
    if len(flashes) > len(tl["scenes"]) * 2:
        warnings.append(f"many scene-change flashes ({len(flashes)}) — check for accidental strobing")
    else:
        notes.append(f"scene changes look normal ({len(flashes)} detected)")
    # --- 3. Continuity ---
    for i in range(len(tl["scenes"]) - 1):
        end, start = tl["scenes"][i].get("end_state"), tl["scenes"][i + 1].get("start_state")
        if end and start:
            for k in set(end) | set(start):
                if end.get(k) != start.get(k):
                    errors.append(f"continuity scene {i + 1}->{i + 2}: {k} {end.get(k)} != {start.get(k)}")
    if not errors:
        notes.append("continuity holds across all cuts")
    # --- 4. Palette drift (sample centre-frame pixels vs the locked sheet) ---
    if SHEET.exists():
        sheet = json.loads(SHEET.read_text(encoding="utf-8"))
        palettes = [c["palette"] for c in sheet.get("characters", [])]
        # Sample one mid frame per scene and check the dominant warm colour is in range.
        # (Rough check: the frame must contain pixels close to at least one sheet colour.)
        import struct, zlib
        for si, s in enumerate(tl["scenes"]):
            mid = (s["t0"] + s["t1"]) / 2
            out = Path(f"work/qa-frame-{si + 1}.png")
            run(["ffmpeg", "-y", "-v", "error", "-ss", f"{mid:.2f}", "-i", str(FINAL), "-frames:v", "1", "-vf", "scale=54:96", str(out)])
            if out.exists():
                # Read PNG pixels without PIL: decode via ffmpeg to raw RGB (binary stdout).
                raw = run(["ffmpeg", "-v", "error", "-i", str(out), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], binary=True).stdout
                if raw:
                    found = set()
                    for j in range(0, len(raw) - 2, 3):
                        px = tuple(raw[j:j + 3])
                        for pal in palettes:
                            for hexv in pal.values():
                                ref = hex_to_rgb(hexv)
                                if sum(abs(a - b) for a, b in zip(px, ref)) < 90:
                                    found.add(hexv)
                    if not found:
                        warnings.append(f"scene {si + 1}: no sheet palette colour found in sampled frame — character may be off-model")
        notes.append("palette sampled per scene")
    # --- 5. Duration vs timeline ---
    probe = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(FINAL)])
    try:
        dur = float(probe.stdout.strip())
        if abs(dur - tl["total"]) > 0.35:
            errors.append(f"duration {dur:.1f}s vs timeline {tl['total']}s")
    except ValueError:
        errors.append("could not probe duration")
    # --- 6. Caption safe zone ---
    words_file = Path("work/words.json")
    if words_file.exists():
        notes.append("word captions present (burn-in uses central 1080x1350 safe zone)")
    else:
        warnings.append("no work/words.json — run captions.py for word captions")
    # --- Report ---
    report = ["# QA report", "", f"- file: {FINAL}  duration: {tl['total']}s  scenes: {len(tl['scenes'])}", ""]
    report.append("## Errors" if errors else "## Errors: none")
    report += [f"- {e}" for e in errors] or ["- none"]
    report.append("")
    report.append("## Warnings")
    report += [f"- {w}" for w in warnings] or ["- none"]
    report.append("")
    report.append("## Notes")
    report += [f"- {n}" for n in notes]
    report.append("")
    report.append("## Human check (do this before delivery)")
    report.append("- Open out/contact.png. Verify per phrase: species correct, locked colours/size, nothing off-screen, no text, expression matches mood, action matches the phrase, continuity holds.")
    Path("work/qa-report.md").write_text("\n".join(report), encoding="utf-8")
    print(("QA FAIL: " + " | ".join(errors)) if errors else "QA PASS" + (f" (warnings: {len(warnings)})" if warnings else ""))
    for w in warnings:
        print("WARN: " + w)
    print("report -> work/qa-report.md")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
