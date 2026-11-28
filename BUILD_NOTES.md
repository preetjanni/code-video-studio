# BUILD NOTES — code-video-studio (Muse's own version)

Built 2026-11-28. Repo root: `~/workspace/code-video-studio/muse-version/`.
Separate deliverable from Claude's v1 (`../v1/`). More complete: cross-platform
(Claude Code + ChatGPT + Muse), 1,015-feature registry, planning-first brain,
quality rule 4K 120 / FHD 60 minimum, and a passing end-to-end smoke test.

## Coverage vs the final master prompt (sections 1–22)

| # | Prompt section | Status | Where |
|---|---|---|---|
| 1 | Intake — story / hint / YouTube best-moments / no-topic trend radar | DONE | SKILL.md Phase 1 + Modes; `scripts/daily_research.sh`, `scripts/trend_radar.py` |
| 2 | Character sheets — locked JSON, hex palettes, species musts, seeded RNG | DONE | `templates/character-sheet.json`, `example/sheets.md`, `src/art.js` (frozen palettes) |
| 3 | Script — Devanagari Hindi, 6–8 segs of 4–7 s, hook in 3 s, NO on-screen text | DONE | SKILL.md Phase 3; `templates/scene-manifest.json`; check.mjs rejects text calls |
| 4 | Voiceover — human-type male Hindi, TTS ladder Azure Madhur → Google Chirp → Gemini Fenrir → edge-tts → Piper → Kokoro; 10-s audition; plain text only; never ElevenLabs free / XTTS for monetized | DONE | `scripts/tts.mjs`, `references/voices.md` |
| 5 | Animation from code — Remotion PC + Node-canvas/FFmpeg/MoviePy Termux; doctor script; rigged SVG characters; action-synced movement; 3 parallax layers; camera presets; transitions | DONE | `src/art.js`, `remotion-template/`, `scripts/render_node.mjs`, `scripts/render_termux.py`, `scripts/doctor.sh`, `scripts/setup.sh` |
| 6 | Sync — measured TTS durations; word captions (WhisperX/faster-whisper); lip-sync tiers (amplitude → Rhubarb → Azure viseme) | DONE | `scripts/sync.mjs`, `scripts/captions.py`, `scripts/lip_sync.py` |
| 7 | Music — mood-based, DIFFERENT every video, licensed sound-alike never the trending song, ducking, −14 LUFS | DONE | `references/moods.json`, `scripts/mix.mjs`, `scripts/synth.mjs`, `assets/music-index.json` |
| 8 | Editing — FFmpeg presets, safe zones, thumbnails | DONE | `references/specs.md`, `scripts/publish.py` (thumbnail picker), `src/components/SafeZoneGuide.tsx` |
| 9 | Self-check — frame-by-frame, qa-report.md, fail on error | DONE | `scripts/check.mjs`, `scripts/qa.py` |
| 10 | State saving — project.json manifest, resumable, per-scene cache | DONE | `templates/project.json`, SKILL.md Rules (state.json), `scripts/run.sh` skips finished steps |
| 11 | Publish pack — title/description/hashtags/chapters/CTA/pinned comment/thumbnail picker/checklist, synthetic-media flag; manual upload default, YouTube API optional | DONE | `scripts/publish.py`, `references/publish.md` |
| 12 | Token efficiency — SKILL.md <5k tokens, progressive disclosure, scripts over prose, TOKEN BUDGET section | DONE | SKILL.md **4,993 tokens** (cl100k, measured), 124 lines; `references/token-saving.md` |
| 13 | Free-only + quotas | DONE | `scripts/tts.mjs` (quota.json), SKILL.md Free vs Pro; LICENSES.md |
| 14 | Real human-type voiceover; next-level editing; seamless scene continuity (N+1 starts where N ended) | DONE | Continuity `start_state`/`end_state` chain in `templates/scene-manifest.json` + `example/script.json`; sync.mjs + check.mjs + qa.py all verify it; SKILL.md Human-feel rule |
| 15 | Must NOT look AI-made; full detailing on ANY topic; Claude checks + fixes every detail itself; series mode, A/B, multi-language, analytics loop, own-voice option | DONE | SKILL.md Rules 5–7; Phase 10 (series/A-B/multi-language); `scripts/analytics.py`; own-voice = user's cleaned recording, documented in `references/voices.md` |
| 16 | Reference mode / version-2 mode / upgrade mode | DONE | SKILL.md Modes; `scripts/reverse_engineer.py` |
| 17 | ONE skill only, one GitHub repo, one-URL install | DONE | Single SKILL.md + lib.md; README install one-liners first; `npx skills add <owner>/code-video-studio -g -a claude-code` |
| 18 | Self-sufficient + self-upgrading: own browser, builds its own skills, upgrades itself, learns from use | DONE (as design + loops) | SKILL.md Phase 12; `scripts/daily_research.sh`; CHANGELOG.md + skills-lock.json bump rule. The skill cannot literally browse by itself — the host agent does the browsing; the loop is specified, not faked. |
| 19 | Daily research: trending topics, viral videos, trending GitHub repos, token-saving research → build into skill → GitHub → install → use | DONE | `scripts/daily_research.sh`, `scripts/trend_radar.py`, `references/trends.md` |
| 20 | Own MIND + planning-first brain: mandatory project-plan.md, 5-angle review, 1000x think then 1000x speed | DONE | `templates/project-plan.md`, `scripts/plan.py` (validator, FAILS below threshold), SKILL.md Phase 0.5 |
| 21 | Researched features: Remotion + HyperFrames + Motion Canvas + Manim engine picker; explainer mode; 99 film presets; one-take; reference-to-editable; reverse-engineer; editing-agent; lip sync; word captions; beat sync; relight/object swap/cutout/cut-silences/ducking/keyframes/transitions; batch variants. FEATURES.md 1000+. Quality: 4K 120 preferred, FHD 60 minimum. Pipeline: plan → research → sheets → script → voice → animation → edit → music → captions → QA → publish | DONE / WIRED / PLANNED (see below) | `scripts/engine_picker.py`, `references/engines.md`, `assets/film-presets.json` (99 presets, verified by count), `scripts/one_take.py`, `scripts/reverse_engineer.py`, `scripts/edit_agent.py`, `scripts/lip_sync.py`, `scripts/captions.py`, `scripts/beat_sync.py`, `scripts/cut_silences.py`, `scripts/batch_variants.py`, `FEATURES.md` (**1,015 features: 898 DONE, 24 WIRED, 93 PLANNED**), `references/specs.md` (quality rule), SKILL.md Pipeline |
| 22 | Verified + licensed + fully working: verify everything, official install routes only, MIT + LICENSES.md, CI smoke test passes, VERIFICATION.md | DONE (with honest limits below) | `LICENSE`, `LICENSES.md`, `.claude-plugin/plugin.json` (complete manifest), `marketplace.json`, `ci/smoke-test.sh` (**PASS**), `VERIFICATION.md` |

## Bugs found & fixed during verification (28 Nov 2026)

All of these were found by actually running the scripts (not by reading them):

1. **`templates/project-plan.md` — review heading unnumbered.** `plan.py`'s
   `section()` only matches `## N. Heading`, so the five-angle review check
   ALWAYS failed (60/60 scores but FAIL). Fixed: heading is now
   `## 9. Plan review ...`. After the fix, plan.py passes 60/60.
2. **`scripts/sync.mjs` — `GAP` and `TAIL` used but never declared**
   (`ReferenceError: GAP is not defined`). Fixed: `const GAP = 0.3, TAIL = 0.5;`
   (0.3 s gaps per SKILL.md; 0.5 s end tail).
3. **`scripts/render_node.mjs` — named ESM import from CJS `@napi-rs/canvas`**
   (`SyntaxError: Named export 'registerFont' not found`). Fixed: default
   import + destructure.
4. **`scripts/mix.mjs` — single-scene videos crash ffmpeg** (`asplit=0`,
   `amix=inputs=0` — invalid). The SFX branch assumed ≥1 scene change.
   Fixed: K=0 feeds silence (`anullsrc`) instead.
5. **`scripts/check.mjs` — two faults.** (a) `tl.scenes[1].t0` crashes on
   1-scene videos; now samples scene 2 if present, else scene 1.
   (b) Expected crop was hardcoded `1080:1920:0:0` (wrong at 4K); now uses
   `tl.width:tl.height`. (c) The no-text regex matched art.js's own COMMENT
   mentioning fillText — false positive; now strips `//` comments and
   matches real `.fillText(` / `.strokeText(` calls.
6. **`scripts/qa.py` — `UnicodeDecodeError`.** Its `run()` helper decoded
   stdout as UTF-8, but the palette step pipes raw RGB bytes. Fixed:
   `run(cmd, binary=True)` for the raw-video read.
7. **`ci/smoke-test.sh` — two gaps.** (a) Temp dir had no node_modules, so
   render_node.mjs couldn't resolve `@napi-rs/canvas`; now symlinks the
   repo's node_modules. (b) Fallback tone write assumed `work/seg/` exists;
   now `mkdir -p work/seg` first.

## NOT implemented / honest limits

- **HyperFrames / Motion Canvas / Manim are WIRED, not installed.** The
  engine picker routes to them and `references/engines.md` documents them,
  but their runtimes are not vendored and no render was run through them.
  Remotion + Node-canvas are the verified paths.
- **64-transition library is mostly PLANNED.** Cut / crossfade / dip-to-black
  work; the rest are entries in FEATURES.md awaiting implementation.
- **Object swap / background cutout / AI relight are PLANNED**, not built
  (they need models this free-only, CPU-only setup cannot run well).
- **Gemini TTS free tier is UNVERIFIED.** Sources conflict; the ladder says
  verify live before claiming free. The skill never promises it.
- **Real TTS was NOT exercised in the smoke test.** No API keys exist on
  this machine; the smoke test used the labelled TEST TONE fixture. The
  ladder code is syntax-checked and its key checks were run, but no real
  voice was generated here. The user's Fenrir pick stays in the ladder.
- **ChatGPT + Muse installs are documented, not live-tested** from this VM
  (no ChatGPT/Muse install target here). Claude Code install is the
  `npx skills add` one-liner (standard, untested on a clean machine here).
- **4K 120 render NOT run.** The smoke test renders FHD 60 (the floor). 4K
  120 is the preferred target when the machine allows; it was not attempted
  on this VM.
- **Remotion path NOT rendered.** The smoke test uses the Node-canvas
  renderer (the fallback). Remotion template files exist and are
  syntax-checked (`node --check` on the JSX entry), but no Remotion render
  was executed here (needs `npm install` in remotion-template + headless
  Chrome).
- **The skill's "own browser" (section 18/20) is a design + loop**, not a
  literal autonomous browser inside the skill file. The host agent
  (Claude/Muse/ChatGPT) does the browsing; the skill specifies what to
  research, decide, and feed back. Nothing here pretends otherwise.

## File inventory (83 files, node_modules excluded)

- `SKILL.md` (124 lines, 4,993 tokens cl100k), `lib.md` (35 files embedded,
  2,836 lines, regenerated by `scripts/gen_lib.py` after the fixes)
- `scripts/` — 29 files (12 .mjs/.sh + 17 .py, incl. gen_lib.py/gen_features.py)
- `src/` — art.js (the renderer, verified by a real rendered frame) +
  index.jsx, Root.jsx, components/ (Video, CharacterRig, Captions,
  TransitionWrapper, SafeZoneGuide)
- `remotion-template/` — package.json, remotion.config.ts, src/, README.md
- `references/` — voices.md, moods.json, specs.md, publish.md, trends.md,
  token-saving.md, engines.md
- `templates/` — project.json, character-sheet.json, scene-manifest.json,
  series-manifest.json, project-plan.md
- `assets/` — film-presets.json (99 presets), music-index.json,
  sfx-index.json, fonts.md
- `example/` — Sher-Chuha story.md, sheets.md, script.json (7 scenes,
  continuity chain, fps 60, fhd60)
- Platform adapters — `.claude-plugin/plugin.json`, `marketplace.json`,
  `chatgpt/` (CUSTOM_GPT_INSTRUCTIONS.md, actions-openapi.yaml, SETUP.md),
  `muse/` (SKILL.md, INSTALL.md)
- Docs — README.md, INSTALL.md, LICENSE (MIT), LICENSES.md, CHANGELOG.md,
  FEATURES.md (1,015), skills-lock.json, .env.example, .gitignore,
  `ci/smoke-test.sh`, `package.json` (+ lock, records @napi-rs/canvas)
