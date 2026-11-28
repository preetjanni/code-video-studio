#!/usr/bin/env python3
"""engine_picker.py — pick the best render engine per video (section 21).
Reads project.json, prints the engine + rationale, writes work/engine.json.
Rules (see references/engines.md): Manim for math/science, Motion Canvas for
vector explainers, HyperFrames for HTML/CSS scenes, Remotion/Node-canvas for
character story reels. project.json "engine" override wins.
Usage: python3 scripts/engine_picker.py [--apply]   (--apply writes the choice into project.json)
"""
import json
import os
import sys
from pathlib import Path

PROJ = Path("project.json")
TIER = "termux" if os.environ.get("TERMUX_VERSION") or os.uname().sysname == "Android" else "pc"


def pick(proj):
    if proj.get("engine") not in (None, "", "auto"):
        return proj["engine"], "user override in project.json"
    topic = (proj.get("title", "") + " " + proj.get("description", "")).lower()
    mode = proj.get("mode", "story")
    math_words = ["equation", "math", "algebra", "calculus", "graph", "formula", "theorem", "गणित", "समीकरण"]
    if any(w in topic for w in math_words) or mode == "math-explainer":
        return ("manim", "math/science explainer — equations and graphs")
    if mode == "explainer":
        return ("motion-canvas", "vector explainer — clean 2D diagrams")
    if mode == "html-scene":
        return ("hyperframes", "HTML/CSS/JS scene")
    if TIER == "termux":
        return ("node-canvas", "Termux tier — Remotion needs Chrome, unavailable on phone")
    return ("remotion", "character story reel on PC — default")


def main():
    proj = json.loads(PROJ.read_text(encoding="utf-8")) if PROJ.exists() else {}
    engine, why = pick(proj)
    Path("work").mkdir(exist_ok=True)
    Path("work/engine.json").write_text(json.dumps({"engine": engine, "rationale": why, "tier": TIER}, indent=1), encoding="utf-8")
    print(f"engine: {engine} ({why}) [tier={TIER}]")
    if "--apply" in sys.argv and PROJ.exists():
        proj["engine"] = engine
        PROJ.write_text(json.dumps(proj, indent=2, ensure_ascii=False), encoding="utf-8")
    # Honest status: only remotion/node-canvas/moviepy are installed by setup.sh.
    if engine in ("manim", "motion-canvas", "hyperframes"):
        print(f"NOTE: {engine} is WIRED, not installed — install it (see references/engines.md), then re-run render.")
        print("Falling back to the built-in renderer until then is the safe choice.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
