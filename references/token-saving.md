# Token saving — how to use Claude MORE with FEWER tokens

Researched 2026-11-28; re-verified daily by `scripts/daily_research.sh`. Apply every rule in this file to the skill itself first.

## The rules (in order of impact)
1. **Progressive disclosure.** SKILL.md <5k tokens, <500 lines. It is a router: workflow steps + "read references/X.md when …" pointers. Heavy detail lives in `references/` and loads only when needed. Scripts are extracted by command (0 output tokens).
2. **Files, not context.** Everything lives in files (`state.json`, `project.json`, `script.json`, `timeline.json`, `work/quota.json`). Never re-read or re-print a file that is already on disk. Edit JSON manifests with str_replace instead of re-generating code.
3. **Cached TTS.** WAVs are cached by hash(text+voice). An edit re-renders only that segment — never the whole voice track.
4. **Draft then final.** Render a 720p draft first (fast, cheap); 1080p final only after the draft passes QA.
5. **Small phases + resume.** Work in small phases with `state.json` checkpoints. If cut off, the next session starts at `cat state.json` — nothing is re-done.
6. **`/clear` and `/compact`.** `/clear` after the Phase 3 approval and between videos. `/compact` if a fix loop gets long. `/cost` and `/context` to watch usage.
7. **Cheap model for fix loops.** `/model` → Haiku for mechanical fix loops; Sonnet only for story/sheets/script judgement.
8. **Lower extended thinking.** e.g. env `MAX_THINKING_TOKENS=4000` for routine steps.
9. **Disconnect unused MCP servers.** Their tool schemas cost tokens every turn.
10. **Deny reads of generated output.** In `.claude/settings.json`, deny reads of `work/**`, `out/**`, `node_modules/**` so they are never dumped into context.
11. **Prompt caching is automatic** — keep prompts stable across turns so the cache hits.
12. **One command per step.** `bash scripts/run.sh all` runs voice → sync → render → mix → check and skips finished steps by file age. ffmpeg runs with `-v error`. Check scripts print a short PASS/FAIL list; view ONE contact sheet, then single frames only for suspects.

## Free-tier reality
- Claude Free has message limits (the skill hit the limit mid-build on 2026-11-28; free usage returned at 7:40 PM the same day). Small phases + file state are what make the skill survive a cut-off.
- No token-saving trick removes the free message limit — it only stretches each message further. Say that honestly; never promise unlimited free use.
