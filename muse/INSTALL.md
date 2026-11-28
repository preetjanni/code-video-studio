# Install — Muse

## One-liner (clone + verify)

```bash
git clone https://github.com/preetjanni/code-video-studio
cd code-video-studio
bash scripts/doctor.sh   # capability check — install anything it says MISS
bash scripts/setup.sh     # installs deps, picks the renderer
bash ci/smoke-test.sh     # 5-second FHD 60 sample, end to end
```

## Use it as a skill

Copy `muse/SKILL.md` into your Muse skills folder (or keep the whole repo
and point Muse at it). The skill file is self-contained: it references the
repo's scripts, templates, references and assets by relative path.

## Requirements

- bash, node 18+, ffmpeg + ffprobe, python 3.10+
- Free API keys (all optional — each missing key just skips that ladder rung):
  `AZURE_SPEECH_KEY` + `AZURE_SPEECH_REGION`, `GOOGLE_TTS_KEY`,
  `GEMINI_API_KEY`, `YOUTUBE_API_KEY` — put them in `.env` (copy
  `.env.example`), never in the repo.
- Optional: `edge-tts` (`pip install edge-tts`), Piper, Kokoro-FastAPI,
  `faster-whisper` (word captions), Rhubarb (lip sync).

## First video

```bash
mkdir -p ~/reels/sher-chuha && cd ~/reels/sher-chuha
cp <repo>/example/script.json .   # or write your own
cp <repo>/templates/project.json .
bash <repo>/scripts/run.sh all
```

Then check `out/final.mp4` + `out/contact.png` + `work/qa-report.md` yourself
before delivering anything.
