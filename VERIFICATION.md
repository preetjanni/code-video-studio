# VERIFICATION — code-video-studio (Muse's own version)

Date: 2026-11-28. Every check below was actually run; results are what the
tools printed. Nothing here is claimed from reading code alone.

## Syntax checks — ALL PASS (28 Nov ~15:38 IST, re-run after fixes)

| Check | Result |
|---|---|
| `node --check` on 7 JS files (tts, sync, render_node, mix, check, synth, gpt_actions_server) | PASS |
| `python -m py_compile` on all 17 .py scripts | PASS |
| `bash -n` on 5 shell scripts (doctor, setup, run, daily_research, smoke-test) | PASS |
| JSON validation on 13 JSON files | PASS |

Re-run after the 28 Nov fixes: `node --check` on sync.mjs / mix.mjs /
check.mjs / render_node.mjs — PASS; `py_compile` qa.py — PASS;
`bash -n` ci/smoke-test.sh — PASS.

## SKILL.md limits — PASS

| Limit | Measured | Result |
|---|---|---|
| < 5,000 tokens (cl100k via tiktoken) | **4,993** | PASS |
| < 500 lines | **124** | PASS |

History: 6,768 → 6,126 → 5,960 → 5,521 → 5,298 → 5,109 → **4,993**.
(The Modes table-to-list conversion failed once on a stale anchor and had
to be re-applied with the exact current text — noted so nobody re-does it.)

## Functional run-tests — ALL PASS (28 Nov, in /tmp/cvs-tests/repo)

| Script | Test | Result |
|---|---|---|
| plan.py | Filled Sher-Chuha project-plan.md (8 scenes, hook, 3 chars, music plan, QA all ticked, 5-angle review) | **PASS** — 60/60, exit 0. (First run FAILED on the unnumbered review heading — template bug, fixed; see BUILD_NOTES.md.) |
| presets.py --list | List all film presets | **PASS** — 100 lines = 99 presets + header |
| engine_picker.py | templates/project.json (story mode, PC tier) | **PASS** — `remotion`, exit 0, work/engine.json written |
| reverse_engineer.py | 4 s test video (2 s red + 2 s blue) | **PASS** — 2 shots detected, VIDEO.md + shots.json + 2 thumbnails |
| synth.mjs | 10 s, mood=story | **PASS** — work/music.wav (882,044 B) + work/sfx.wav written |
| beat_sync.py | synth music.wav | **PASS** — 7 beats → work/beats.json; `--apply` with no timeline reports "no timeline to apply to" (correct, not a crash) |
| edit_agent.py | "music louder in scene 3" (mood 1.0, capped) + "music quieter in scene 2" (0.8 → 0.6) | **PASS** — both directions correct, backup work/timeline.json.bak written |
| batch_variants.py | 2-row CSV (v1 Sher / v2 Chuha) | **PASS** — variants/v1 + variants/v2 project.json with correct titles |
| lip_sync.py | synth music.wav as voice_full.wav | **PASS** — 599 frames → work/visemes.json (`{"mode":"amplitude","fps":...,"mouth":[...]}`) |

## CI smoke test — PASS (28 Nov ~10:16 IST, exit 0)

`bash ci/smoke-test.sh` — 5-second sample, FHD 60, end-to-end:

| Stage | Result |
|---|---|
| TTS ladder | **NO KEY WORKED** (no API keys on this machine) → labelled TEST TONE fixture used (`work/voice_used.txt` = "TEST-TONE-FIXTURE (not a real voice)"). Real TTS not exercised — see limits. |
| sync.mjs | PASS — timeline 3.2 s, 1 seg, 1 scene (WARN: seg 2.5 s, want 4–7 — expected for a 2.5 s tone) |
| render_node.mjs | PASS — 192 frames rendered (frame 0/192, 150/192 logged) → out/silent.mp4 |
| mix.mjs | PASS — out/final.mp4 (synth pad, mood=story) |
| check.mjs | **AUTO-CHECKS PASS** — probe 1080×1920 60.0 fps h264+aac, 3.2 s, LUFS −13.6 (within ±1.5 of −14). WARNs only: below 4K 120 target; duration outside 50–95 s reel target (both expected for a 5 s smoke sample). |
| qa.py | **QA PASS** (warnings: 1) — "no work/words.json — run captions.py" (expected; captions not part of the smoke run). |
| Output | `out/final.mp4` — 385,427 bytes, h264 1080×1920 @60 fps + aac, 3.2 s. |
| Visual check | One frame extracted at 1.5 s and viewed: lion (dense mane, amber eyes, broad muzzle, tuft tail) + small grey mouse (big round ears) in a green jungle clearing with sun + light rays, vertical, **no text**. The renderer genuinely draws the characters. |

Bugs found by the smoke test and fixed (all in BUILD_NOTES.md): sync.mjs
missing GAP/TAIL; render_node.mjs CJS import; mix.mjs single-scene asplit=0;
check.mjs scenes[1] crash + hardcoded crop + comment false-positive;
qa.py binary-stdout decode; smoke-test.sh node_modules + work/seg gaps.

## Install tests — PARTIAL (honest)

| Platform | Result |
|---|---|
| Claude Code (`npx skills add`) | **UNVERIFIED on a clean machine.** One-liner is the standard `npx skills add <owner>/code-video-studio -g -a claude-code`; plugin manifest (`.claude-plugin/plugin.json`) is complete — name, version, description, author, license, repository, homepage, keywords, no empty fields. Not executed against a fresh Claude Code install from this VM. |
| ChatGPT (Custom GPT + actions) | **UNVERIFIED live.** Instructions + OpenAPI spec (9 operations) + SETUP.md written; no ChatGPT install target exists on this VM. |
| Muse | **UNVERIFIED live.** `muse/SKILL.md` + `muse/INSTALL.md` written; no Muse install target on this VM. |
| Local dep install | **PASS** — `npm install @napi-rs/canvas` succeeded (12 s, loads OK: `node -e "require('@napi-rs/canvas')"` prints "canvas OK"). `package.json` + `package-lock.json` record it. |
| Remotion template install | **NOT RUN** — `remotion-template/package.json` exists; no `npm install` + render executed here (needs headless Chrome). |

## TTS voices — NOT live-tested here

No API keys exist on this machine (Azure / Google / Gemini). The ladder
code is syntax-checked and its key-presence checks were exercised by the
smoke run (all absent → fallback). No real voice was generated in this
build. The user's Fenrir pick stays in the ladder at rung 3 with a
verify-live-first rule. **Do not claim any voice was heard in this build.**

## 4K 120 — NOT run

Smoke test renders FHD 60 (the floor). 4K 120 is the preferred target
(specs.md, check.mjs WARNs below it); it was not attempted on this VM.

## Summary

- Syntax: PASS. SKILL.md limits: PASS (4,993 tokens / 124 lines).
- Functional run-tests: 9/9 PASS.
- Smoke test: PASS end-to-end (exit 0), with the TEST TONE fixture standing
  in for real TTS.
- Installs on 3 platforms: documented, NOT live-tested (see table).
- Real TTS voices, 4K 120 render, Remotion render: NOT run — listed as
  limits, not claimed.
