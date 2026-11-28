# TTS ladder — free Hindi male voices (read before Phase 4)

Order matters: try rung 1 first; fall to the next only when the rung fails, bills, or sounds robotic in the 10-second audition. Never jump to a lower rung first. Quotas are tracked in `work/quota.json` (chars used per engine per month).

## The ladder

| # | Engine | Voice (male Hindi) | Free quota | Commercial? | Notes |
|---|---|---|---|---|---|
| 1 | **Azure Speech F0** | `hi-IN-MadhurNeural` (also Arjun, Rehaan, Kunal) | 0.5M neural chars/mo, perpetual | **Yes** | Primary. SSML rate/pitch/pause/style. `mstts:viseme` events + word boundaries via Speech SDK — the only free-tier path with native lip-sync data. Needs `AZURE_SPEECH_KEY` + `AZURE_SPEECH_REGION`. |
| 2 | **Google Cloud TTS** | `hi-IN-Chirp3-HD-*` male (Chirp 3 HD) | 1M chars/mo Chirp 3 HD / Neural2 | **Yes** | Most natural cloud voice. Needs `GOOGLE_TTS_KEY` and billing enabled on the project (card) even for the free tier. WaveNet free tier is 1M or 4M depending on source — verify. |
| 3 | **Gemini Flash TTS** | Newest flash-tts model from ListModels, voice **Fenrir** | **VERIFY LIVE FIRST** — sources conflict (one says free, one says it bills per token) | Developer terms; free-tier content may be used to improve Google products | Most expressive (2-speaker dialogue in one request, inline tags `[whispering]`, `[short pause]`, `[laughing]`). Needs free `GEMINI_API_KEY` from aistudio.google.com. If it 403s or bills, skip silently. |
| 4 | **edge-tts** (no key) | `hi-IN-MadhurNeural` | Unlimited (unofficial) | Grey area — use for drafts/personal; prefer rungs 1–2 for monetized videos | Zero-setup fallback. `pip install edge-tts`. |
| 5 | **Piper** (offline) | `hi_IN-rohan-medium`, `hi_IN-pratham-medium` (64 MB each) | Unlimited, offline, CPU | Yes (check each voice's training-data rights) | Mid-tier neural quality; no emotion control. Set `PIPER_MODEL` to the `.onnx` path. |
| 6 | **Kokoro-82M** (offline) | `hm_omega`, `hm_psi` (both graded C by the author) | Unlimited, CPU, Apache-2.0 | **Yes** | 82M params, ~300 MB ONNX. Male presets are weaker; use only when rungs 1–5 all fail. |

## NEVER use for monetized videos
- **ElevenLabs free** (10k credits/mo) — no commercial licence, requires attribution, and audio made on free stays non-commercial even after upgrading.
- **Coqui XTTS-v2** — CPML licence is non-commercial.
- **Fish Speech free** — non-commercial.
- **Suno / MusicGen output** — Suno free is non-commercial and Suno owns the song.

## Own-voice cloning (optional, PC only)
Clone ONLY your own voice (or a consented voice): **F5-TTS / GPT-SoVITS / CosyVoice** (MIT/Apache, self-hosted, needs GPU — T4/Apple Silicon). Clone once, reuse forever, monetize legally. Never clone anyone else's voice.

## Human-feel voice rules (Phase 4)
- SSML `<break>` after every sentence (natural breath pause); emphasis on emotional words; question intonation on questions.
- 2-speaker dialogue = 2 different voices in one Gemini request, or two Azure voices mixed.
- Per-line re-synthesis when emotion changes; Gemini expressive tags where the story asks.
- **10-second audition before the full render.** Check HUMAN feel, not just intelligibility. Robotic → next rung, never compromise.
- Plain Hindi text only — a style prefix gets SPOKEN aloud. The script aborts if Latin/digits appear in narration text.
- Devanagari burns quota faster than it looks: every matra/halant/anusvara is a character. Chunk per scene/sentence.
- Hinglish/code-switching: Azure continuous language-ID `[hi-IN,en-IN]` and Google handle it best; Kokoro/Piper struggle with Roman Hindi.
- WAVs are cached by hash(text+voice) — an edit re-renders only that segment.

## Per-language voices
- Punjabi: Azure `pa-IN-GurpreetNeural` (male) / `pa-IN-SimranNeural`; Google `pa-IN-Chirp3-HD-*`.
- English (Indian): Azure `en-IN-PrabhatNeural` (male); Google `en-IN-Chirp3-HD-*`.
