#!/usr/bin/env python3
"""edit_agent.py — editing-agent mode (section 21): describe the edit in words,
the agent works the timeline. Rule-based parser for a defined grammar — it only
does what it can verify, and it always writes a backup first.
Grammar (one instruction per call):
  "cut scene N at Xs"            -> split scene N at X seconds into the scene
  "remove silences"             -> drop silence regions from work/cuts.json
  "music louder in scene N"     -> raise scene N mood by 0.2 (max 1.0)
  "music quieter in scene N"    -> lower scene N mood by 0.2 (min 0.0)
  "make scene N slower"         -> set scene N camera to 'static'
  "make scene N faster"         -> set scene N camera to 'dolly'
  "rename scene N to <set>"     -> change the scene set
  "delete scene N"              -> remove scene N (keeps numbering sane)
Usage: python3 scripts/edit_agent.py "music louder in scene 3"
"""
import json
import re
import shutil
import sys
from pathlib import Path

TL = Path("work/timeline.json")


def load():
    if not TL.exists():
        print("edit_agent: work/timeline.json missing — run syn first")
        sys.exit(1)
    shutil.copy(TL, TL.with_suffix(".json.bak"))
    return json.loads(TL.read_text(encoding="utf-8"))


def save(tl, note):
    TL.write_text(json.dumps(tl, indent=1), encoding="utf-8")
    print(f"edit_agent: {note} (backup: work/timeline.json.bak)")


def scene(tl, n):
    if not (1 <= n <= len(tl["scenes"])):
        print(f"edit_agent: no scene {n} (have {len(tl['scenes'])})")
        sys.exit(1)
    return tl["scenes"][n - 1]


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    instr = " ".join(sys.argv[1:]).strip().lower()
    tl = load()
    m = re.match(r"cut scene (\d+) at ([\d.]+)s", instr)
    if m:
        n, at = int(m.group(1)), float(m.group(2))
        s = scene(tl, n)
        if not (0 < at < s["t1"] - s["t0"]):
            print(f"edit_agent: cut at {at}s is outside scene {n} ({s['t0']:.1f}-{s['t1']:.1f}s)")
            return 1
        cut_t = s["t0"] + at
        # Split phrases at the cut point; the second half becomes a new scene.
        ph1 = [p for p in s["phr"] if p["t0"] < cut_t]
        ph2 = [p for p in s["phr"] if p["t0"] >= cut_t]
        if not ph1 or not ph2:
            print("edit_agent: cut point falls between phrases only — pick a time inside a phrase")
            return 1
        s2 = dict(s)
        s2["phr"] = ph2
        s2["t0"] = cut_t
        s["phr"] = ph1
        s["t1"] = cut_t
        tl["scenes"].insert(n, s2)
        save(tl, f"cut scene {n} at {at}s -> new scene {n + 1}")
        return 0
    if instr == "remove silences":
        cuts_file = Path("work/cuts.json")
        if not cuts_file.exists():
            print("edit_agent: run cut_silences.py first")
            return 1
        cuts = json.loads(cuts_file.read_text(encoding="utf-8"))["cuts"]
        # Shift every phrase after each silence region earlier by its duration.
        removed = 0.0
        for c in sorted(cuts, key=lambda x: x["start"]):
            shift = c["duration"]
            for s in tl["scenes"]:
                for p in s["phr"]:
                    if p["t0"] >= c["start"]:
                        p["t0"] -= shift
                        p["t1"] -= shift
                if s["t0"] >= c["start"]:
                    s["t0"] -= shift
                    s["t1"] -= shift
            tl["total"] -= shift
            removed += shift
        save(tl, f"removed {len(cuts)} silences ({removed:.1f}s total)")
        return 0
    m = re.match(r"music (louder|quieter) in scene (\d+)", instr)
    if m:
        s = scene(tl, int(m.group(2)))
        s["mood"] = round(min(1.0, max(0.0, s["mood"] + (0.2 if m.group(1) == "louder" else -0.2))), 2)
        save(tl, f"scene {m.group(2)} mood -> {s['mood']}")
        return 0
    m = re.match(r"make scene (\d+) (slower|faster)", instr)
    if m:
        s = scene(tl, int(m.group(1)))
        s["camera"] = "static" if m.group(2) == "slower" else "dolly"
        save(tl, f"scene {m.group(1)} camera -> {s['camera']}")
        return 0
    m = re.match(r"rename scene (\d+) to (\S+)", instr)
    if m:
        s = scene(tl, int(m.group(1)))
        s["set"] = m.group(2)
        save(tl, f"scene {m.group(1)} set -> {s['set']}")
        return 0
    m = re.match(r"delete scene (\d+)", instr)
    if m:
        n = int(m.group(1))
        scene(tl, n)
        del tl["scenes"][n - 1]
        save(tl, f"deleted scene {n}")
        return 0
    print("edit_agent: instruction not understood. Grammar:")
    print(__doc__)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
