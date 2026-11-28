#!/usr/bin/env python3
"""render.py — Python render router (used by the ChatGPT actions server and
any Python-only caller). Picks the renderer from work/engine.json (or
engine_picker.py) and runs it. Never invents a renderer — falls back to the
built-in Node-canvas / MoviePy paths with a clear message.
Usage: python3 scripts/render.py [--draft]
"""
import json
import subprocess
import sys
from pathlib import Path


def main():
    engine = "node-canvas"
    ej = Path("work/engine.json")
    if ej.exists():
        engine = json.loads(ej.read_text(encoding="utf-8")).get("engine", engine)
    else:
        r = subprocess.run([sys.executable, "scripts/engine_picker.py"], capture_output=True, text=True)
        print(r.stdout.strip())
        if ej.exists():
            engine = json.loads(ej.read_text(encoding="utf-8")).get("engine", engine)
    print(f"render: engine={engine}")
    if engine == "remotion":
        rc = subprocess.run(["bash", "scripts/run.sh", "render"]).returncode
        if rc:
            print("render: Remotion failed — falling back to Node-canvas")
            return subprocess.run(["node", "scripts/render_node.mjs"]).returncode
        return rc
    if engine in ("manim", "motion-canvas", "hyperframes"):
        print(f"render: {engine} is WIRED, not installed — install it (references/engines.md),")
        print("  then re-run. Falling back to Node-canvas for now.")
        return subprocess.run(["node", "scripts/render_node.mjs"]).returncode
    if engine == "termux":
        return subprocess.run([sys.executable, "scripts/render_termux.py"]).returncode
    return subprocess.run(["node", "scripts/render_node.mjs"]).returncode


if __name__ == "__main__":
    raise SystemExit(main())
