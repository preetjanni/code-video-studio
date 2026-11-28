#!/usr/bin/env python3
"""tts.py — Python wrapper for the TTS ladder (used by the ChatGPT actions
server and on Termux where node may be absent). Delegates to node tts.mjs when
node exists; otherwise runs the zero-key edge-tts / Piper CLIs directly.
Usage: python3 scripts/tts.py [--audition "text"]
"""
import json
import subprocess
import sys
from pathlib import Path


def node_available():
    return subprocess.run(["node", "--version"], capture_output=True).returncode == 0


def edge_tts(text, out):
    r = subprocess.run(["edge-tts", "--voice", "hi-IN-MadhurNeural", "--rate=-4%",
                        "--text", text, "--write-media", str(out)], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError("edge-tts failed: " + r.stderr[:200])
    return "edge-tts:hi-IN-MadhurNeural"


def piper_tts(text, out):
    model = __import__("os").environ.get("PIPER_MODEL", "")
    if not model:
        raise RuntimeError("no PIPER_MODEL set")
    r = subprocess.run(["piper", "-m", model, "-f", str(out)], input=text, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError("piper failed: " + r.stderr[:200])
    return "piper:" + model


def main():
    if node_available():
        print("tts.py: delegating to node scripts/tts.mjs (full ladder)")
        return subprocess.run(["node", "scripts/tts.mjs"]).returncode
    print("tts.py: node not found — direct edge-tts/Piper path (zero-key only)")
    text = sys.argv[sys.argv.index("--audition") + 1] if "--audition" in sys.argv else None
    if text:
        try:
            used = edge_tts(text, Path("work/audition.mp3"))
            print(f"audition ok: {used}")
            return 0
        except Exception as e:
            print(f"edge-tts failed ({e}); trying Piper...")
            try:
                used = piper_tts(text, Path("work/audition.wav"))
                print(f"audition ok: {used}")
                return 0
            except Exception as e2:
                print(f"no TTS rung worked: {e2}")
                return 1
    print("tts.py: need script.json + node for the full ladder, or --audition 'text' for a direct test")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
