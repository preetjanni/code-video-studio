#!/usr/bin/env python3
"""one_take.py — one-take mode (section 21): one continuous camera, no cuts.
Transforms work/timeline.json (with backup) so the whole video plays as a single
unbroken shot: every scene uses a continuous 'dolly' camera, transitions are
removed, and continuity states are forced to chain (scene N+1 start == scene N end).
The renderer draws the dolly as one smooth path across the whole video.
Usage: python3 scripts/one_take.py [--restore]
"""
import json
import shutil
import sys
from pathlib import Path

TL = Path("work/timeline.json")


def main():
    if "--restore" in sys.argv:
        bak = TL.with_suffix(".json.bak")
        if bak.exists():
            shutil.copy(bak, TL)
            print("one_take: timeline restored from backup")
            return 0
        print("one_take: no backup found")
        return 1
    if not TL.exists():
        print("one_take: work/timeline.json missing — run syn first")
        return 1
    shutil.copy(TL, TL.with_suffix(".json.bak"))
    tl = json.loads(TL.read_text(encoding="utf-8"))
    for s in tl["scenes"]:
        s["camera"] = "dolly"
        s["transition"] = "none"
    # Force continuity chain: each scene starts where the previous ended.
    for i in range(1, len(tl["scenes"])):
        prev_end = tl["scenes"][i - 1].get("end_state") or {}
        if prev_end:
            tl["scenes"][i]["start_state"] = dict(prev_end)
    TL.write_text(json.dumps(tl, indent=1), encoding="utf-8")
    print(f"one_take: {len(tl['scenes'])} scenes -> single continuous dolly, no cuts (backup: work/timeline.json.bak)")
    print("  render with: bash scripts/run.sh render")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
