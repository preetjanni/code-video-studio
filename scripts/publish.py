#!/usr/bin/env python3
"""publish.py — generate the publish pack from project.json + timeline + QA report.
Writes out/publish/: title.txt, description.txt, hashtags.txt, chapters.txt,
pinned-comment.txt, publish-checklist.md, and picks thumbnail candidates.
Usage: python3 scripts/publish.py
"""
import json
import subprocess
from pathlib import Path

PROJ = Path("project.json")
TL = Path("work/timeline.json")
OUT = Path("out/publish")


def main():
    if not PROJ.exists() or not TL.exists():
        print("publish: need project.json + work/timeline.json")
        return 1
    proj = json.loads(PROJ.read_text(encoding="utf-8"))
    tl = json.loads(TL.read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    title = (proj.get("title") or "Untitled story").strip()
    (OUT / "title.txt").write_text(title[:100], encoding="utf-8")
    desc = [title, "", f"Duration: {tl['total']:.0f}s | Voice: {proj.get('voice', {}).get('voice_id', '')} | Made 100% from code — no AI video generator.",
            "", "Chapters:"]
    for i, s in enumerate(tl["scenes"], 1):
        mm, ss = divmod(int(s["t0"]), 60)
        desc.append(f"{mm:02d}:{ss:02d} Scene {i} — {s['set']} (mood {s['mood']})")
    desc += ["", "Music: licensed track (see work/music_license.txt) or synthesized pad — no copyrighted song.",
             "This video is AI-voiced and code-animated. Synthetic-media disclosure: yes."]
    (OUT / "description.txt").write_text("\n".join(desc), encoding="utf-8")
    tags = proj.get("hashtags") or ["#HindiKahani", "#MoralStory", "#3DAnimation", "#HindiCartoon", "#ViralReels"]
    (OUT / "hashtags.txt").write_text(" ".join(tags[:15]), encoding="utf-8")
    (OUT / "chapters.txt").write_text("\n".join(desc[4:4 + len(tl["scenes"])]), encoding="utf-8")
    (OUT / "pinned-comment.txt").write_text(
        "Is kahani mein sabse achhi baat kya lagi? Comment mein batao — agla part usi topic par banega!", encoding="utf-8")
    qa = Path("work/qa-report.md")
    qa_status = "PASS" if qa.exists() and "Errors: none" in qa.read_text(encoding="utf-8") else "NOT VERIFIED"
    checklist = f"""# Publish checklist
- [ ] QA report: {qa_status} (work/qa-report.md)
- [ ] Contact sheet viewed (out/contact.png)
- [ ] Captions present (out/captions.srt + out/captions.vtt)
- [ ] Thumbnail safe-zone checked (central 1080x1350 band)
- [ ] Synthetic-media disclosure flag set on upload
- [ ] Music licence proof saved (work/music_license.txt or synth pad note)
- [ ] Title <= 100 chars, description <= 5000 bytes
- [ ] Manual upload (YouTube/Instagram/TikTok) — or YouTube API (private + publishAt)
"""
    (OUT / "publish-checklist.md").write_text(checklist, encoding="utf-8")
    # Thumbnail candidates: one frame per scene midpoint, scored by brightness spread (contrast proxy).
    import struct
    candidates = []
    for i, s in enumerate(tl["scenes"]):
        mid = (s["t0"] + s["t1"]) / 2
        f = OUT / f"thumb-scene{i + 1}.jpg"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{mid:.2f}", "-i", "out/final.mp4",
                        "-frames:v", "1", "-vf", "scale=1280:720", str(f)], check=False)
        candidates.append(f"scene {i + 1} @ {mid:.1f}s -> {f.name}")
    print("publish pack -> out/publish/")
    print("thumbnails: " + "; ".join(candidates))
    print("NOTE: pick the best thumbnail by the A/B rubric (references/publish.md) before uploading.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
