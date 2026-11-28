---
name: code-video-studio
description: Makes finished videos 100% from code — Reels/Shorts and long-form — locked character sheets, human-type male Hindi voiceover, action-synced animation, mood music, word captions, frame-by-frame self-check. Free-only. Use for a story/hint, a video link, a version 2 or upgrade, no topic, or a series. Claude Code, ChatGPT, Muse.
---

# code-video-studio — Muse version (v2)

Free only: no paid API/plan/credits/watermark. Needs bash + node 18+ + ffmpeg (+ python 3.10 for Termux).
`SKILL` = folder holding this file. Code lives in `$SKILL/lib.md` and is only EXTRACTED, never read. Full detail lives in `references/` — read a file only when its phase says so.

**MIND — this skill thinks, it is not a command list.** It researches (trend radar, daily research), decides (best story/voice/music/thumbnail — by rubric), plans (Phase 0.5), checks itself (frame-by-frame QA + plan review), and improves itself (self-upgrade + analytics loops). When something is missing it fetches it itself; when a new capability is needed it builds it itself.

## Rules (always)
1. State in `state.json`. On start: `cat state.json 2>/dev/null`; if the user says continue, jump to that phase.
2. Never print/read: lib.md, scripts/*, src/art.js (str_replace only), timeline.json, wav/mp4. Use command output (<15 lines).
3. Talk to the user only twice: approval gate, delivery (or a blocker).
4. Reply in the language they write; story/script is Devanagari Hindi unless another language is chosen (Phase 10).
5. **Human-feel rule (never break):** the video, voiceover and editing must look/sound human-made — no robotic pacing, no perfect symmetry, no generic stock transitions. Mandatory imperfections: sway, blinks, breathing, uneven pacing, human grade, room tone + foley. If it looks AI-made, it fails.
6. **Full detailing, every video, any topic:** smallest detail is mandatory — lion = mane layers + strand spikes, muzzle + whisker dots, amber eyes, nose shine, chest fur tuft, paw claws, ear inner, tail tuft; mouse = big round ears (pink inside + inner ring), whiskers, pink nose, tapered tail, front paws, belly fur; jungle = 2-layer trees (trunk + 3-layer canopy + hanging vines), far tree-line silhouettes, bushes, 5-petal flowers, falling leaves, fireflies at night, 110 swaying grass blades + foreground tufts, light rays, ground. Set-aware vegetation palettes (dawn/day/flash/night/gold). Sleeping = closed-eye arcs, never staring eyes.
7. Never deliver an unchecked render. If unfixable, say exactly what is wrong.
8. Never download/re-upload a reference or competitor video, never copy its audio/video/script. Analyse style only; rewrite in your own words.
9. Never use a trending commercial song. Discover the trend, then match a LICENSED sound-alike by mood/BPM.
10. **QUALITY: 4K 120fps preferred, FHD 60fps minimum — never below; H.264 + AAC, −14 LUFS, no bars, no watermark.** `check.mjs` fails below FHD 60.
11. **VERIFY BEFORE SHIPPING: every claim, script, licence, install step, voice and render path is tested. If something cannot be verified, fix it or remove it and say so plainly (see VERIFICATION.md). Nothing unverified ships.**

## Modes (detect from the user, then follow the matching intake)
- `full`: story/script → use as-is
- `hint`: one-line hint → expand to a 60–90 s Hindi flip story
- `none`: nothing → trend radar (Phase 1b) picks the topic
- `reference`: video/reel link → analyse style → rebuild SAME style from code, fresh script
- `v2`: "Iska version 2 banao" → same topic, better: new hook, 1–2 scenes or ending
- `upgrade`: their own video file → analyse flaws → rebuild upgraded from code (never edit the original)
- `explainer`: a topic → narrated explainer: voiceover + subtitles + chapter bar
- `reverse-engineer`: any video file/link → shot-by-shot breakdown + remake plan, then rebuild (or export as editable timeline)
- `edit-agent`: "Is edit ko aise badlo" → describe the edit in words (`edit_agent.py`)
- `one-take`: "Ek hi shot mein banao" → continuous camera, no cuts (`one_take.py`)
- `series`: a series idea → episode manifest (`templates/series-manifest.json`), one episode per run
- `batch`: a CSV of variants → one template → 100s of personalised variants (`batch_variants.py`)
- `A/B`: "Do version banao" → 2 renders, pick by the rubric in `references/publish.md`
- `multilingual`: "Teeno bhasha mein" → same video in Hindi, Punjabi, English

## Pipeline (one skill, one repo, one run)
`plan → research → sheets → script → voice → animation → edit → music → captions → QA → publish pack`. All 1045 features in `FEATURES.md`. Engines: Remotion + HyperFrames + Motion Canvas + Manim (`scripts/engine_picker.py` picks per video). Extra tools: 99 film presets, beat sync, cut-silences, lip sync, batch variants, one-take.

## Phase 0 — SETUP (once per video)
```
SKILL=<skill folder>; mkdir -p ~/reels/<english-slug> && cd ~/reels/<english-slug>
node -e 'const f=require("fs"),p=require("path");const s=f.readFileSync(process.argv[1],"utf8");for(const m of s.matchAll(/```\w*\n(?:\/\/|#) FILE: (\S+)\n([\s\S]*?)\n```/g)){f.mkdirSync(p.dirname(m[1]),{recursive:true});f.writeFileSync(m[1],m[2]+"\n")}' $SKILL/lib.md
bash scripts/doctor.sh        # capability check
bash scripts/setup.sh
```
Termux first time: `pkg install -y nodejs ffmpeg python && pip install edge-tts faster-whisper moviepy pillow`. If `@napi-rs/canvas` fails, use `proot-distro install ubuntu` and rerun inside it; do not fake a render.
Keys (all free, in `.env`, never in the repo): `AZURE_SPEECH_KEY` + `AZURE_SPEECH_REGION` (F0, 0.5M/mo); `GOOGLE_TTS_KEY` (1M/mo, billing must be enabled); `GEMINI_API_KEY` (free — verify the free tier live first, sources conflict); `YOUTUBE_API_KEY` (10k/day, optional — yt-dlp keyless search is the fallback). No key → that rung is skipped.

## Phase 0.5 — THINK & PLAN (mandatory — no frame renders before the plan exists)
THINK 1000x, then execute at 1000x speed. Write `project-plan.md` (`templates/project-plan.md`): (1) topic + why it will work (trend evidence); (2) hook (first 3 s, exact words) + promise + payoff; (3) script outline, one line per scene; (4) locked character sheets; (5) scene list (set, mood, camera, transition, continuity states); (6) edit plan; (7) music plan (mood → licensed search terms, never the trending song); (8) QA checklist.
**PLAN REVIEW** — fix your plan from five angles BEFORE producing: **Viewer** (watch past 3 s? hook strong? ending worth sharing?) · **Editor** (tight pacing? cuts have reasons? continuity holds?) · **Writer** (beats visible? flip lands? moral one line?) · **Musician** (music fits each scene? different from last video?) · **Marketer** (title/thumbnail travel? topic actually trending?).
Run `python3 scripts/plan.py` — it scores the plan and FAILS below threshold. Fix, re-run, then proceed. **No frame renders before a passing plan.** After it passes: parallel steps, cached assets, ready templates, one run (`bash scripts/run.sh all`).

## Phase 1 — STORY -> `story.md`
`full` → use as-is. `hint` → expand. `none` → trend radar: `bash scripts/daily_research.sh` (or `references/trends.md` if fresh <24 h), pick the top topic by view-velocity (views ÷ days since upload).
`reference` → `reference.md`: style notes + what to change, never the original script. `v2` → read previous `project.json` + `script.json`; list what changes and what stays. `upgrade` → `upgrade-notes.md`: flaws + rebuild improvements.
Story: Hindi, 60–90 s spoken (~170–230 words), emotional, ends with a FLIP: the last beat answers "why did he do it?" (motive), not "what did he do?". Tests (winner + why in 3 lines at the top of story.md): ≤3 characters; ≤3 settings; every beat is a visible physical action; twist = hidden motive revealed by an image; moral in one line.
Then `echo '{"phase":"sheets"}' > state.json`.

## Phase 2 — SHEETS -> `sheets.md` + `templates/character-sheet.json` (before any animation)
Per character, terse key:value (≤25 lines). Locked JSON schema: `templates/character-sheet.json`. Include: look, palette `<role>=#hex` (MUST equal hexes in src/art.js), size (px width, ratio vs others), anatomy musts (3+ unmistakable species features — lion != cat: mane+tuft tail+round ears+broad muzzle; mouse != dog: big round ears+pointed snout+thin long tail+tiny body), personality, expressions (calm/angry/soft/scared/happy). Settings: `scene# | set | place | light | time | mood 0-1`.
New species: add a draw function in src/art.js (copy `lion()`/`mouse()`) with the sheet palette BEFORE rendering. Sheet palette is the single source of truth. Seeded RNG only (`Remotion.random()`, never `Math.random()`). Frozen character JSON, voice ID, palette.

## Phase 3 — SCRIPT -> `script.json` + APPROVAL GATE
Schema — `templates/scene-manifest.json`: `{"title":"..","lang":"hi","scenes":[{"set":"dawn","mood":0.3,"camera":"push-in","segs":[{"ph":[["phrase","action"]]}]}]}`
Rules: 6–8 scenes (long-form: as many as needed, in chapters); 1–2 segs per scene; each seg 4–7 s (~11–17 Hindi words); a seg = 2–3 phrases of 3–10 words, each phrase has ONE visible action name (ACT list, Phase 6) that happens exactly when spoken; Devanagari + `।,?!—` only; on-screen text is a PER-VIDEO TOGGLE (default OFF for story reels — zero text; user asks for text → `captions.enabled: true` in `timeline.json`, Phase 5 burns word-synced captions in); scene `mood` 0–1 drives music volume, peak 1.0 at the climax.
**Seamless continuity (mandatory):** scene N+1 starts EXACTLY where scene N ended — position, pose, props, lighting, camera carry over. Each scene's `end_state` MUST equal the next scene's `start_state` (qa.py fails otherwise). Match cuts, J/L cuts, sound bridges. Jump cuts only when the story demands one.
GATE: show sheets.md (compact) + Hindi lines by scene + estimated length. Ask for approval/edits. STOP. On "ok": `echo '{"phase":"voice","approved":true}' > state.json`. Do not render before this.

## Phase 4 — VOICE (human-type, never robotic)
`bash scripts/run.sh voice` → `work/seg/NN.wav` per segment, silence-trimmed, loudness-matched. Ladder: `references/voices.md`. Order: (1) **Azure F0 `hi-IN-MadhurNeural`** (male, primary) — SSML prosody + `mstts:viseme`; (2) **Google Chirp 3 HD** (male); (3) **Gemini Flash TTS** (voice **Fenrir**) — verify free tier LIVE first; (4) **edge-tts `hi-IN-MadhurNeural`** (free, no key); (5) **Piper `hi_IN-rohan-medium`** (offline); (6) **Kokoro-82M `hm_omega`** (offline).
Only plain Hindi text is sent (aborts on Latin/digits/style text). **Never** ElevenLabs free or Coqui XTTS-v2 for monetized videos (non-commercial). Never a child/cartoon voice. Human-feel: SSML `<break>` after sentences; emphasis on emotional words; question intonation; 2 voices for 2 speakers; re-synthesize per line when emotion changes. **10-second audition first** — check HUMAN feel; if robotic, move one rung down, never compromise. Engine → `work/voice_used.txt`; quotas → `work/quota.json`. Changed one line? Delete only that wav and rerun voice.

## Phase 5 — SYNC + CAPTIONS (automatic)
`bash scripts/run.sh syn` measures every wav with ffprobe, lays segments on a timeline (0.3 s gaps), splits each segment into phrases by letter-count share of its duration, writes `work/timeline.json` (+`src/timeline.json`). Warns if a seg is outside 3.5–8 s: fix that text, redo Phase 4 for it.
Word captions: `python3 scripts/captions.py` → `work/words.json` + `out/captions.srt` + `out/captions.vtt`. Bundle Noto Sans Devanagari (TTF files in `assets/fonts/` — never rely on a system font). Max 20–25 chars/line, 1–2 lines.
**Burned-in captions (toggle):** default OFF (zero-text story reels). When the user asks for on-screen text, set `captions: {enabled: true, style: "pill-amber", position: "lower-third"}` in `timeline.json` — `scripts/render_node.mjs` then burns word-synced captions from `work/words.json` via `src/captions-draw.js` (art.js itself NEVER draws text — `check.mjs` fails on any fillText in art.js). Style "pill-amber": deep-indigo rounded pill + amber border; spoken words cream, the word being spoken RIGHT NOW amber + glowing + pops bigger, with an amber underline; auto-fit font (62→44 px) so a phrase never exceeds 2 lines; words are assigned to their phrase BY COUNT (never by float time edges). First-phrase words start at `segs[0].t0` (0.2 s lead-in), never at 0. Faster-whisper word timestamps win when installed; otherwise the phrase-timing fallback (even split inside each phrase window). `check.mjs` verifies words.json exists + covers the timeline when captions are ON.
Lip-sync (highest the machine supports): (a) amplitude mouth + blink; (b) **Rhubarb** (MIT) → visemes → 7–9 mouth shapes; (c) Azure `mstts:viseme` or MFA phonemes. Sync is post-processing on any WAV.

## Phase 6 — ANIMATION (code only, `src/art.js`)
One drawing file (Canvas2D) drives both renderers. Every phrase tweens actors to the action's target state over 80% of the phrase. ACT keys: `lx lup lpaw mx mal net cub zoom cut shake`, `lmood mmood` (calm|angry|soft|scared|happy). Built-in actions: `sit proud mouse_in paw_up plead plead2 laugh stare flash cub_cry unflash paw_down mouse_run net_fall struggle mouse_back cut2 cut free smile end`. New beat? Add one line to `ACT`, e.g. `pounce:{lx:.4,lpaw:1.2}`. `build()` throws on unknown actions/sets and warns `STATIC phrase` if nothing moves: fix every warning.
Quality floor (in art.js, keep it): 3 parallax layers, light rays, leaves/fireflies, per-set lighting + crossfade, vignette, blink + breathing + tail sway, mood-driven face, run cycle, rope-by-rope cutting, camera zoom, **camera presets** (`kenburns`, `push-in`, `handheld`, `dolly`), **transitions** (fade/slide/wipe + whoosh), grain + sway. **Full-detailing scene builder (in art.js):** `trees()` — far tree-line silhouettes + 2 big frame-edge trees (tapered trunk, branches, 3-layer canopy, hanging vine); `bushesFlowers()` — mid-ground bushes + 16 swaying 5-petal flowers (pink/yellow/white); `fallingLeaves()` — 16 drifting leaves; `fireflies()` — 12 glowing dots (night only); `grassBlades()` — 110 swaying blades + 9 tall foreground tufts; `VEG` set palettes (dawn/day/flash/night/gold) so vegetation changes with the light. Character micro-detail: lion mane strand spikes, muzzle whisker dots, nose shine, chest fur tuft, paw claws, ear inner shading, sleeping = closed-eye arcs; mouse ear inner ring, pink nose, tapered curling tail, front paws, belly fur. No stills, no slideshow, no text calls in art.js.

## Phase 7 — RENDER + MIX + CHECK
`bash scripts/run.sh all` (voice → syn → render → mix → check; skips finished steps).
- **Render:** Remotion `npx remotion render src/index.jsx Main out/silent.mp4 --codec=h264 --crf=18 --concurrency=${CONC:-2}`; fallback `scripts/render_node.mjs`; Termux `python3 scripts/render_termux.py`. 1080×1920, fps from script.json (60; 120 on PC ≥8 cores). Draft 720p, final 1080p (or 4K 120).
- **Music:** `references/moods.json` — mood → BPM/key/search terms. Pick a LICENSED track (Pixabay / YT Audio Library / Meta Sound Collection — check per-source platform limits) with the trending sound's mood/BPM, **never the trending song itself**. Different track every video (last 20 in `work/music_history.json`). No download → synthesized pad in `scripts/synth.mjs`.
- **Mix** (`scripts/mix.mjs`): music gain follows scene `mood`, ducked under voice (sidechain), pop SFX at scene changes, `loudnorm` I=-14 TP=-1.5, mux `-c:v copy -c:a aac -b:a 192k -movflags +faststart` → `out/final.mp4`.
- **Check** (`node scripts/check.mjs` + `python3 scripts/qa.py`): ffprobe (1080×1920, fps≥60, h264+aac, duration = timeline), LUFS ±1.5 of −14, voice present every segment, no silence >1 s, voice ≥ 8 dB above music, no text calls in art.js (captions only via `src/captions-draw.js` when `captions.enabled`), cropdetect = full frame, continuity holds, `out/contact.png` + `qa-report.md`.
- **THEN YOU LOOK:** view `out/contact.png` once: species + locked colours/size, no broken shapes, nothing off-screen, no text, expression and action match the phrase, continuity holds. Suspicious tile → `node scripts/check.mjs frame <seconds>` → `out/f.png`.

## Phase 8 — FIX LOOP (max 5 rounds)
Wrong shape/colour → `lion()`/`mouse()` constants in art.js (match sheets.md). Action not visible / wrong time → ACT numbers or phrase split. Seg too long/short → rewrite that line, delete its wav. Voice weak/gap/robotic → rerun voice for that seg, or move one rung down. Continuity break → fix the next scene's `start_state`. Music too loud / wrong mood → lower gain or re-pick from moods.json. LUFS/bars/fps fail → loudnorm / render flags. Repeat until PASS AND the contact sheet looks right. Then `{"phase":"done"}`.

## Phase 9 — PUBLISH PACK
`python3 scripts/publish.py` → `out/publish/`: title (≤100 chars), description, hashtags, chapters, end-screen/CTA, pinned comment, `publish-checklist.md`, thumbnail picker (frames scored by face/contrast/legibility → 1280×720 + 1080×1920 cover), YouTube `containsSyntheticMedia` note. Manual upload by default; optional YouTube API upload + scheduling (`private` + `publishAt`, OAuth — `references/publish.md`). Instagram/TikTok: manual or official APIs. Deliver `out/final.mp4` (Termux: `cp out/final.mp4 ~/storage/downloads/`) + a note (≤8 lines): story + why chosen, duration, voice, music, checks passed, anything not perfect.

## Phase 10 — SERIES / A-B / MULTI-LANGUAGE
- **Series/batch:** `templates/series-manifest.json` — one story → N episodes / N hooks; shared stingers; character/voice/style lock identical across parts; render queue with per-video manifest.
- **A/B:** 2 hooks × 2 thumbnails × 2 captions; render 720p drafts, pick the winner by the rubric in `references/publish.md`.
- **Multi-language:** translate (Hindi → Punjabi/English) → re-time → re-render; one manifest per language, same scenes, same sheets. Voice ladder per language (`pa-IN` / `en-IN` Azure voices).

## Phase 11 — ANALYTICS LOOP
`python3 scripts/analytics.py` — with `YOUTUBE_API_KEY`, fetch views/retention; otherwise read `work/analytics.csv`. Winning patterns → `references/trends.md`; losing patterns → `work/do-not-repeat.md`.

## Phase 12 — DAILY RESEARCH + SELF-UPGRADE (daily, or on demand)
`bash scripts/daily_research.sh` → `references/trends.md` (daily): trending topics, viral videos, trending GitHub repos, token-saving research. Whatever is useful gets built into THIS skill, uploaded to the same GitHub repo, installed, and used. After every video + feedback: update SKILL.md/lib.md, bump `CHANGELOG.md` + `skills-lock.json`, save, push. Use → feedback → improve → new version.

## TOKEN BUDGET
Story: write once, no alternatives; "why chosen" = 3 lines. Sheets: key:value + hex only. Script: write script.json directly; approval once as Hindi lines only. Voice: one command; never listen/print audio; per-segment cache. Animation: library extracted by command (0 output tokens); str_replace single ACT lines/constants only; never print art.js. Editing: one command (`run.sh all`); ffmpeg `-v error`; steps skip when output is newer. Check: short PASS/FAIL list; view ONE contact sheet, then suspect frames only.
General (Claude Code, all free): `/clear` after Phase 3 approval and between videos; `/compact` on long fix loops; `/cost` + `/context` to watch usage; `/model` → Sonnet/Haiku for fix loops; lower thinking (`MAX_THINKING_TOKENS=4000`); keep CLAUDE.md tiny; disconnect unused MCP servers; deny reads of `work/**`, `out/**`, `node_modules/**`. Prompt caching is automatic.

## Free vs Pro / quotas
Same pipeline. Free-plan limits are handled by small phases + files + resume via state.json: if cut off, next session starts at `cat state.json`. Quotas (`work/quota.json`): YouTube API 10,000 units/day; Azure F0 0.5M TTS chars/mo; Google TTS 1M chars/mo; Gemini TTS — verify live, never promise; Instagram Reels API 300 MB/file. Remotion is free for ≤3 people (source-available, not MIT — MIT alternatives: Motion Canvas, Revideo, HyperFrames).

## Platform notes
- **Claude Code:** `npx skills add <owner>/code-video-studio -g -a claude-code`, or `git clone` to `~/.claude/skills/code-video-studio`, or plugin (`/plugin marketplace add <owner>/code-video-studio`). Files in `.claude-plugin/`.
- **ChatGPT:** Custom GPT — import `chatgpt/CUSTOM_GPT_INSTRUCTIONS.md` as instructions, add `chatgpt/actions-openapi.yaml` as an Action (talks to `scripts/gpt_actions_server.py` at `http://localhost:8787`; no cloud server, no keys leave your machine).
- **Muse:** copy `muse/SKILL.md` to `~/workspace/custom-skills/code-video-studio/SKILL.md` (see `muse/INSTALL.md`).
