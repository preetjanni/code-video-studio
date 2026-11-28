# code-video-studio

**Makes finished videos 100% from code — Reels/Shorts (9:16) and long-form (16:9), any length.** Locked character sheets, human-type male Hindi voiceover, action-synced code animation, mood music, word captions, and a mandatory frame-by-frame self-check. **Free-only — no paid API, plan, or credits.**

Pipeline: `plan → research → character sheets → script → voice → animation → edit → music → captions → QA → publish pack` — all in one skill, one repo, one run.

## Install — pick your platform

### Claude Code (one-liner)

```bash
npx skills add preetjanni/code-video-studio -g -a claude-code
```

Or as a plugin (marketplace format — `plugin.json` + `marketplace.json` in this repo):

```bash
git clone https://github.com/preetjanni/code-video-studio
# Claude Code: /plugin marketplace add ./code-video-studio
```

### ChatGPT (Custom GPT + local actions)

```bash
git clone https://github.com/preetjanni/code-video-studio
cd code-video-studio
python3 scripts/gpt_actions_server.py 8787
```

Then follow `chatgpt/SETUP.md` (paste `CUSTOM_GPT_INSTRUCTIONS.md`, import `actions-openapi.yaml`).

### Muse

```bash
git clone https://github.com/preetjanni/code-video-studio
cd code-video-studio
bash scripts/doctor.sh && bash scripts/setup.sh && bash ci/smoke-test.sh
```

Full steps: `muse/INSTALL.md`. Full install guide (all platforms): `INSTALL.md`.

## First video

```bash
mkdir -p ~/reels/sher-chuha && cd ~/reels/sher-chuha
cp <repo>/example/script.json .   # the worked Sher-Chuha example
cp <repo>/templates/project.json .
bash <repo>/scripts/run.sh all
# -> out/final.mp4 + out/contact.png + work/qa-report.md
```

## Quality

**4K 120fps preferred, Full HD 60fps minimum — never below.** H.264 + AAC, −14 LUFS, no black bars, no watermark. `check.mjs` fails the build below FHD 60.

## What is inside

| Path | What it is |
|---|---|
| `SKILL.md` | The skill (<500 lines, <5k tokens) — read this first |
| `lib.md` | All scripts as fenced FILE blocks (generated from the real files) |
| `scripts/` | 33 scripts: TTS ladder, sync, render, mix, QA, publish, research, edit-agent, beat sync, 99 film presets, batch variants, reverse-engineer, … |
| `src/art.js` | The 2D character renderer (lion, mouse, jungle — rewritten from scratch) |
| `references/` | voices, moods, specs, publish, trends, engines, token-saving |
| `templates/` | project.json, character-sheet.json, scene-manifest.json, series-manifest.json, project-plan.md |
| `assets/` | music-index, sfx-index, 99 film presets, fonts note |
| `FEATURES.md` | 1015-feature registry (DONE / WIRED / PLANNED) |
| `remotion-template/` | Remotion 4.x template project |
| `example/` | Worked Sher-Chuha example (story, sheets, script.json) |
| `chatgpt/` | Custom GPT instructions + OpenAPI actions spec + setup |
| `muse/` | Muse-format skill + install steps |
| `.claude-plugin/` | plugin.json + marketplace.json |
| `VERIFICATION.md` | Every check's pass/fail result — nothing unverified ships |

## The skill has its own mind

It thinks before it builds: a mandatory planning phase (`project-plan.md`,
reviewed from five angles — viewer, editor, writer, musician, marketer),
trend research, self-checking, and a self-upgrade loop. Planning is slow and
careful; execution is fast (parallel steps, cached assets, one run end-to-end).

## Free-only, fully licensed

MIT licensed (see `LICENSE`). Every dependency's licence is listed in
`LICENSES.md`. No ElevenLabs free / XTTS-v2 for monetized videos
(non-commercial). No copyrighted music — licensed tracks or synthesized pads
only. No paid API, plan, or credits anywhere.

## Verify before shipping

Every claim, script, dependency licence, install step, voice and render path
is tested — see `VERIFICATION.md`. If something cannot be verified, it is
fixed or removed and said so plainly. Nothing unverified ships.
