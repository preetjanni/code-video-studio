# INSTALL.md — code-video-studio

## Requirements

- bash, **node 18+**, **ffmpeg + ffprobe**, **python 3.10+**
- 2 GB free disk (renders + cache)
- Optional: `edge-tts` (`pip install edge-tts`), Piper, Kokoro-FastAPI,
  `faster-whisper` (word captions), Rhubarb (lip sync), `yt-dlp` (keyless trend search)

## 1. Clone

```bash
git clone https://github.com/preetjanni/code-video-studio
cd code-video-studio
```

## 2. Check the machine

```bash
bash scripts/doctor.sh
```

It prints the capability tier (PC / Termux) and REFUSES to promise what the
machine cannot do. Install anything marked MISS, then re-run.

## 3. Install dependencies

```bash
bash scripts/setup.sh
```

PC: installs Remotion 4.x + canvas, picks the Remotion renderer.
Termux/phone: installs `@napi-rs/canvas`, picks the Node-canvas renderer.

## 4. Keys (all free, all optional)

Copy `.env.example` to `.env` and fill in what you have. A missing key just
skips that ladder rung — the skill still works with the rungs that remain.

| Key | What it unlocks | Free tier |
|---|---|---|
| `AZURE_SPEECH_KEY` + `AZURE_SPEECH_REGION` | Azure TTS, hi-IN-MadhurNeural (primary voice) | F0: 0.5M chars/month |
| `GOOGLE_TTS_KEY` | Google Chirp 3 HD | 1M chars/month (billing must be enabled) |
| `GEMINI_API_KEY` | Gemini Flash TTS, voice Fenrir | Free — **verify live first, sources conflict** |
| `YOUTUBE_API_KEY` | Trend radar + analytics (10k units/day) | Free |

Never commit `.env`. Never paste a key into a chat.

## 5. Smoke test

```bash
bash ci/smoke-test.sh
```

Renders a 5-second sample end to end at FHD 60 and runs the full check.
It must PASS before you call the install working.

## 6. Install on your platform

- **Claude Code:** `npx skills add preetjanni/code-video-studio -g -a claude-code`
  (or plugin marketplace — see `.claude-plugin/plugin.json`).
- **ChatGPT:** see `chatgpt/SETUP.md`.
- **Muse:** see `muse/INSTALL.md`.

## 7. First video

```bash
mkdir -p ~/reels/sher-chuha && cd ~/reels/sher-chuha
cp <repo>/example/script.json .
cp <repo>/templates/project.json .
bash <repo>/scripts/run.sh all
```

Check `out/final.mp4`, `out/contact.png` and `work/qa-report.md` yourself
before delivering anything.
