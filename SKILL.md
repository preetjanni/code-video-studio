---
name: code-video-studio
description: Makes a finished 1080x1920 Hindi story Reel 100% from code - multi-scene animation, separate narrator/character voices, ducked background music, burned-in synced captions, -14 LUFS - and verifies it. Free tools only. Use when the user wants a story/reel/short video made from code.
---

# code-video-studio

Free only: no paid API, credits or watermark. Needs bash, node 18+, python 3.10+, ffmpeg, a Devanagari font (`fonts-noto-core`). `SKILL` = the folder containing this file. Everything the skill needs is in that folder: `scripts/make.py`, `scripts/render.mjs`, `scripts/setup.sh`, `src/art.js`, `examples/sher-chuha.json`.

## Steps
1. Setup, once: `bash $SKILL/scripts/setup.sh` (installs kokoro-onnx, @napi-rs/canvas, downloads the Kokoro model ~340 MB from GitHub).
2. Write `script.json` in the working folder (format below). Hindi story, 45-60 s, at most 3 characters, ends with a twist or moral. Show the Hindi lines to the user once and wait for approval, unless they already said to go ahead.
3. Build: `python3 $SKILL/scripts/make.py script.json out`. It voices every line, builds the timeline, renders, writes and ducks the music, mixes to -14 LUFS, and runs the checks. Exit code 0 means every numeric check passed. Output: `out/final.mp4`, `out/report.json`, `out/contact.png`.
4. Look at `out/contact.png` (one frame per line). Check: the right character is speaking, captions readable and not covering the characters, scenes change, no cut-off shapes. Fix and rebuild (max 5 rounds).
5. Deliver `out/final.mp4` plus a short note: duration, voices, checks, any known flaw.

## script.json
```
{"title":"..","scenes":[{"set":"day","mood":0.5,"camera":"dolly","lines":[["n","Hindi text","rest"],["sher","...","roar"]]}]}
```
- `set`: dawn, day, flash, night, gold. `mood` 0-1 sets music level. `camera`: static, dolly, pan, zoom-in, orbit, handheld, shake.
- Speakers: `n` narrator, `sher` (lion), `chuha` (mouse). Text is Devanagari with `।,?!` only (no Latin letters or digits). One line = 3-10 words.
- Actions: idle, rest, sleep, run, paw, roar, trap, cut. `set` flash draws the rope net; `cut` removes the ropes one by one during that line.
- New character or action: edit `src/art.js` (copy the `lion()` / `mouseChar()` pattern, str_replace only), then add the speaker to `VOICES` in `make.py` and to `WHO` in `render.mjs`.

## Fixed behaviour
- Voices: Kokoro (Apache-2.0, commercial use allowed): narrator hm_omega, lion hm_psi pitched down, mouse hf_beta pitched up. Each line is its own audio clip, so captions and mouth movement are timed exactly to the speech.
- Captions are burned in: speaker name, line text, the word being spoken highlighted. They sit in the lower part of the frame, below the characters. Only the speaker's mouth moves.
- Music is original (synthesized by code, no copyright), lowered under every voice by sidechain compression.
- Quality: 1080x1920, 30 fps, H.264 (crf 20) + AAC 192k, -14 LUFS, true peak <= -1 dBTP, no watermark.
- `make.py` fails if: size/fps/codecs wrong, duration outside 45-95 s, loudness off by more than 1 LU, voice less than 8 dB over music, or the music is inaudible in pauses.

## Optional deeper check
Transcribe `out/final.mp4` with any free Hindi speech model (for example sherpa-onnx Whisper) and compare each line with the script. Do not claim voices are correct without this or listening.
