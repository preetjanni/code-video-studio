#!/usr/bin/env python3
"""presets.py — 99 film-style presets (section 21).
Each preset is an ffmpeg filter chain (colour grade + vignette + grain) applied
to out/final.mp4 -> out/final-<preset>.mp4. Presets are defined in
assets/film-presets.json (99 entries, 3 intensities each: subtle/standard/strong).
No LUT files needed — pure ffmpeg filters, so nothing to download.
Usage: python3 scripts/presets.py --list
       python3 scripts/presets.py <preset-name> [--intensity subtle|standard|strong]
       python3 scripts/presets.py <preset-name> --all-intensities
"""
import json
import subprocess
import sys
from pathlib import Path

PRESETS = Path("assets/film-presets.json")
FINAL = Path("out/final.mp4")
INTENSITIES = {"subtle": 0.5, "standard": 1.0, "strong": 1.6}


def load():
    if not PRESETS.exists():
        print("presets: assets/film-presets.json missing")
        sys.exit(1)
    return json.loads(PRESETS.read_text(encoding="utf-8"))


def expand(template, params, intensity):
    """Expand a family template: offsets scale by k; sat/con scale around 1."""
    k = INTENSITIES[intensity]
    vals = {}
    for key, v in params.items():
        if key in ("sat", "con"):
            vals[key] = round(1 + (v - 1) * k, 3)
        else:
            vals[key] = round(v * k, 3)
    return template.format(**vals)


def filter_for(name, intensity, data):
    p = data["presets"].get(name)
    if not p:
        return None
    fam = data["families"][p["f"]]
    params = dict(fam["params"])
    params.update(p.get("t", {}))
    return expand(fam["template"], params, intensity)


def apply_preset(name, intensity, data):
    filt = filter_for(name, intensity, data)
    if filt is None:
        print(f"presets: unknown preset '{name}' — run --list")
        return 1
    out = Path(f"out/final-{name}-{intensity}.mp4")
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(FINAL), "-vf", filt,
                        "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
                        "-c:a", "copy", "-movflags", "+faststart", str(out)],
                       capture_output=True, text=True)
    if r.returncode:
        print(f"presets: ffmpeg failed: {r.stderr[:200]}")
        return 1
    print(f"presets: {name} ({intensity}) -> {out}")
    return 0


def main():
    data = load()
    if "--list" in sys.argv:
        for name in sorted(data["presets"]):
            p = data["presets"][name]
            print(f"  {name:28s} {p['f']:12s} {p['n']}")
        print(f"total: {len(data['presets'])} presets x 3 intensities")
        return 0
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    name = sys.argv[1]
    intensity = "standard"
    if "--intensity" in sys.argv:
        intensity = sys.argv[sys.argv.index("--intensity") + 1]
    if "--all-intensities" in sys.argv:
        rc = 0
        for inten in ("subtle", "standard", "strong"):
            rc |= apply_preset(name, inten, data)
        return rc
    if not FINAL.exists():
        print("presets: out/final.mp4 missing — render first")
        return 1
    return apply_preset(name, intensity, data)


if __name__ == "__main__":
    raise SystemExit(main())
