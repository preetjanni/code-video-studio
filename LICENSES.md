# LICENSES.md — every dependency + its licence (section 22)

The skill itself is **MIT** (see `LICENSE`). This file lists every dependency
the skill uses, directly or via a script, with its licence and what it is for.
No licence violations. No non-commercial-only component is used for monetized
videos. No copyrighted music.

## The skill itself

| Component | Licence | Notes |
|---|---|---|
| code-video-studio (this repo: SKILL.md, scripts, src, templates, docs) | MIT | Copyright (c) 2026 Preet Jani |
| Sher-Chuha worked example (story, sheets, script.json) | MIT (same repo) | Original story structure; the user's own story words |

## Render engines

| Dependency | Licence | Used for | Status |
|---|---|---|---|
| Remotion 4.x | **Source-available licence** (NOT MIT/OSI) — free for individuals and companies up to 3 people | PC render path | See remotion.dev licensing; companies >3 people need a paid licence |
| HyperFrames | Apache-2.0 | HTML/CSS/JS → MP4 engine option | WIRED (picker + install steps; not installed here) |
| Motion Canvas | MIT | Vector explainer engine option | WIRED |
| Manim | MIT | Math/science explainer engine option | WIRED |
| @napi-rs/canvas | MIT | Node-canvas renderer (Termux + fallback) | Installed by setup.sh |
| MoviePy | MIT | Termux DRAFT renderer | Optional |
| Pillow | HPND (BSD-like) | Termux DRAFT frame drawing | Optional |
| React / React DOM | MIT | Remotion template | Installed by setup.sh (PC) |
| FFmpeg | LGPL-2.1+ / GPL-2.0+ (build-dependent; the binaries used here are LGPL builds unless a GPL filter is enabled) | Encode, mux, mix, probe, filters | System dependency |
| faster-whisper | MIT | Word-level captions (CPU) | Optional |
| WhisperX | BSD-2-Clause | Word-level captions (GPU, alternative) | Optional, not installed |

## Voices (TTS)

| Dependency | Licence | Used for | Status |
|---|---|---|---|
| Azure Speech (hi-IN-MadhurNeural) | Commercial service, free tier F0 (0.5M chars/mo) | Primary voice | Key required (free tier) |
| Google Cloud TTS (Chirp 3 HD) | Commercial service, free tier 1M chars/mo | Second voice | Key required (free tier, billing enabled) |
| Gemini Flash TTS (Fenrir) | Commercial service, free tier — **verify live, sources conflict** | Third voice | Key required (free) |
| edge-tts | MIT (unofficial client of Microsoft's free endpoint) | Zero-key fallback voice | Optional |
| Piper (hi_IN-rohan / pratham) | MIT | Offline fallback voice | Optional |
| Kokoro-82M / Kokoro-FastAPI | Apache-2.0 | Local fallback voice | Optional |
| Rhubarb Lip Sync | BSD-3-Clause (MIT-style) | 15-viseme lip sync | Optional |
| Noto Sans Devanagari (font) | **SIL Open Font License 1.1** | Devanagari captions | Bundle it — see assets/fonts.md |

## Music & sound

| Dependency | Licence | Used for | Status |
|---|---|---|---|
| Pixabay Music | Pixabay Content Licence (free, commercial use, no attribution required — keep the download proof) | Licensed music tracks | Download per video; save proof in work/music_license.txt |
| YouTube Audio Library | YouTube Audio Library licence (free for YouTube videos; check per-track terms) | Licensed music tracks | YouTube uploads only — do NOT reuse on Instagram/TikTok |
| Meta Sound Collection | Meta licence (free for Facebook/Instagram) | Licensed music tracks | Facebook/Instagram only |
| Synthesized pad (scripts/synth.mjs) | MIT (this repo) | Copyright-free fallback music | Built-in, always available |

## Explicitly NOT used (licence reasons)

| Component | Why not |
|---|---|
| ElevenLabs free tier (10k credits/mo) | Non-commercial licence — forbidden for monetized videos |
| Coqui XTTS-v2 | Non-commercial licence — forbidden for monetized videos |
| Trending commercial songs | Copyrighted — discover the trend, match a licensed sound-alike |
| Any reference/competitor video, audio, or script | Copyrighted — analyse style only, rebuild from code |

## Fonts

| Font | Licence |
|---|---|
| Noto Sans Devanagari | SIL Open Font License 1.1 — free to use, bundle, and redistribute with the licence text |

If a dependency's licence changes, update this file and re-verify before the
next release. Nothing ships with an unverified licence.
