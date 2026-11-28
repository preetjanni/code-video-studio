#!/usr/bin/env python3
"""captions.py — word-level captions from the rendered voice track.
Uses faster-whisper (CPU) or WhisperX (GPU) with word timestamps.
Writes work/words.json (TikTok-style word highlight) + out/captions.srt + out/captions.vtt.
Falls back to phrase timing from work/timeline.json when no ASR is installed.
Usage: python3 scripts/captions.py [--model tiny|base|small]
"""
import json
import subprocess
import sys
from pathlib import Path

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "tiny"
VOICE = Path("work/voice_full.wav")
TL = Path("work/timeline.json")


def write_sidecars(words):
    def fmt(t):
        h, m, s = int(t // 3600), int((t % 3600) // 60), t % 60
        return f"{h:02d}:{m:02d}:{s:06.3f}"

    def fmt_srt(t):
        return fmt(t).replace(".", ",")
    srt, vtt = [], ["WEBVTT", ""]
    for i, w in enumerate(words):
        srt += [str(i + 1), f"{fmt_srt(w['start'])} --> {fmt_srt(w['end'])}", w["word"], ""]
        vtt += [f"{fmt(w['start'])} --> {fmt(w['end'])}", w["word"], ""]
    Path("out").mkdir(exist_ok=True)
    Path("out/captions.srt").write_text("\n".join(srt), encoding="utf-8")
    Path("out/captions.vtt").write_text("\n".join(vtt), encoding="utf-8")


def fallback_from_timeline():
    tl = json.loads(TL.read_text(encoding="utf-8"))
    words = []
    for s in tl["scenes"]:
        for p in s["phr"]:
            n = max(1, len(p["txt"].split()))
            dur = (p["t1"] - p["t0"]) / n
            for j, w in enumerate(p["txt"].split()):
                words.append({"word": w, "start": round(p["t0"] + j * dur, 3), "end": round(p["t0"] + (j + 1) * dur, 3)})
    return words


def main():
    if not VOICE.exists() or not TL.exists():
        print("captions: need work/voice_full.wav + work/timeline.json (run voice+syn first)")
        return 1
    words = None
    try:
        from faster_whisper import WhisperModel
        model = WhisperModel(MODEL, device="cpu", compute_type="int8")
        segments, _ = model.transcribe(str(VOICE), word_timestamps=True, language="hi")
        words = [{"word": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)}
                 for seg in segments for w in (seg.words or []) if w.word.strip()]
        print(f"captions: faster-whisper ({MODEL}) -> {len(words)} words")
    except ImportError:
        print("captions: faster-whisper not installed — falling back to phrase timing (less precise)")
    except Exception as e:
        print(f"captions: faster-whisper failed ({e}) — falling back to phrase timing")
    if not words:
        words = fallback_from_timeline()
        print(f"captions: phrase-timing fallback -> {len(words)} words")
    Path("work").mkdir(exist_ok=True)
    Path("work/words.json").write_text(json.dumps({"words": words}, ensure_ascii=False, indent=1), encoding="utf-8")
    write_sidecars(words)
    print("captions ok -> work/words.json + out/captions.srt + out/captions.vtt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
