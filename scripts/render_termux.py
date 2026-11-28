#!/usr/bin/env python3
"""render_termux.py — Termux/phone render path.
1. If node + @napi-rs/canvas are available, delegate to scripts/render_node.mjs
   (same art.js, same look as PC).
2. Else, MoviePy + Pillow DRAFT renderer: draws the same timeline with
   gradient skies, parallax hills, sun/moon, simple character shapes in the
   locked palette, and the net — clearly a DRAFT. The PC path gives the full
   detailed render. Never fake a full render.
Usage: python3 scripts/render_termux.py [--draft-720]
"""
import json
import math
import os
import subprocess
import sys
from pathlib import Path

W, H = 1080, 1920
TL = Path("work/timeline.json")
ART = Path("src/art.js")


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def lerp(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def main():
    if not TL.exists():
        print("render_termux: work/timeline.json missing — run syn first")
        return 1
    # Path 1: node canvas renderer (full quality)
    node_ok = subprocess.run(["node", "-e", "require('@napi-rs/canvas')"], capture_output=True).returncode == 0
    if node_ok and ART.exists():
        print("render_termux: node canvas available — using render_node.mjs (full quality)")
        return subprocess.run(["node", "scripts/render_node.mjs"]).returncode
    # Path 2: MoviePy + Pillow draft
    try:
        from PIL import Image, ImageDraw
        from moviepy import VideoClip
    except ImportError as e:
        print(f"render_termux: need node+canvas OR moviepy+pillow ({e})")
        print("  try: npm i @napi-rs/canvas   OR   pip install moviepy pillow")
        return 1
    tl = json.loads(TL.read_text(encoding="utf-8"))
    fps = tl.get("fps", 30)
    total = tl["total"]
    SETS = {
        "dawn": ((255, 159, 110), (255, 224, 163), (58, 125, 63)),
        "day": ((89, 184, 245), (214, 241, 255), (70, 162, 79)),
        "flash": ((122, 106, 138), (224, 195, 160), (106, 106, 85)),
        "night": ((10, 16, 48), (34, 48, 106), (22, 53, 31)),
        "gold": ((255, 143, 85), (255, 231, 160), (63, 143, 68)),
    }
    LION = {"body": (217, 154, 53), "mane": (122, 61, 16), "muzzle": (246, 213, 138)}
    MOUSE = {"body": (154, 154, 166), "ear": (179, 179, 191), "inner": (242, 167, 183)}

    def scene_at(t):
        for s in reversed(tl["scenes"]):
            if t >= s["t0"]:
                return s
        return tl["scenes"][0]

    def frame(t):
        sc = scene_at(t)
        top, bot, grass = SETS.get(sc["set"], SETS["day"])
        img = Image.new("RGB", (W, H))
        d = ImageDraw.Draw(img)
        for y in range(0, int(H * 0.72), 4):
            d.line([(0, y), (W, y)], fill=lerp(top, bot, y / (H * 0.72)))
        # sun / moon
        sx, sy = int(W * 0.6), int(H * 0.12)
        d.ellipse([sx - 90, sy - 90, sx + 90, sy + 90], fill=(255, 250, 225))
        # parallax hills
        for li, (col, y0, amp) in enumerate([(grass, 0.55, 40), (lerp(grass, (0, 0, 0), 0.15), 0.62, 55), (lerp(grass, (255, 255, 255), 0.1), 0.7, 70)]):
            pts = [(x, int(H * y0 + math.sin(x * 0.004 + li * 2 + t * 0.1) * amp)) for x in range(-10, W + 11, 30)]
            pts += [(W, H), (0, H)]
            d.polygon(pts, fill=col)
        d.rectangle([0, int(H * 0.7), W, H], fill=grass)
        # characters (draft silhouettes in locked palette)
        gy = int(H * 0.72)
        d.ellipse([W * 0.35, gy - 260, W * 0.65, gy - 40], fill=LION["body"])          # lion body
        d.ellipse([W * 0.42, gy - 380, W * 0.62, gy - 180], fill=LION["mane"])          # mane
        d.ellipse([W * 0.47, gy - 330, W * 0.57, gy - 230], fill=LION["muzzle"])        # muzzle
        d.ellipse([W * 0.72, gy - 90, W * 0.82, gy - 20], fill=MOUSE["body"])           # mouse body
        d.ellipse([W * 0.73, gy - 150, W * 0.77, gy - 110], fill=MOUSE["ear"])          # ear
        d.ellipse([W * 0.77, gy - 150, W * 0.81, gy - 110], fill=MOUSE["ear"])          # ear
        # vignette
        vig = Image.new("L", (W, H), 0)
        vd = ImageDraw.Draw(vig)
        vd.ellipse([-W * 0.25, -H * 0.25, W * 1.25, H * 1.25], fill=255)
        black = Image.new("RGB", (W, H), (0, 0, 0))
        img = Image.composite(img, black, vig.point(lambda p: 255 - int((255 - p) * 0.35)))
        return img

    def make_frame(t):
        import numpy as np
        return np.array(frame(t))

    print("render_termux: DRAFT renderer (MoviePy+Pillow) — full detail needs the PC path")
    clip = VideoClip(make_frame, duration=total).with_fps(fps)
    out = "out/silent.mp4"
    Path("out").mkdir(exist_ok=True)
    clip.write_videofile(out, codec="libx264", fps=fps, preset="veryfast",
                         ffmpeg_params=["-pix_fmt", "yuv420p", "-crf", "18"], logger=None)
    print("render ok (DRAFT) -> out/silent.mp4")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
