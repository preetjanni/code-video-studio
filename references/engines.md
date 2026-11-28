# Render engines — pick the best engine per video (read: Phase 7)

The skill is engine-agnostic. `scripts/engine_picker.py` picks one per video from
`project.json` (topic, style, format, machine tier). Default: Remotion on PC,
Node-canvas on Termux. Never force one engine for every video.

| Engine | License | Best for | Install | Limits |
|---|---|---|---|---|
| **Remotion 4.x** | Source-available, free ≤3 people | Motion-graphics reels, React components, precise timing, the default story-reel path | `npm i remotion@4 @remotion/cli@4` (PC only — needs headless Chrome) | Not MIT; not on Termux (no Chrome) |
| **HyperFrames** | Apache-2.0 | HTML/CSS/JS → MP4; web-style kinetic typography, DOM-based scenes | `pip install hyperframes` or `npx hyperframes` (check upstream README for the current command) | Newer project — verify the CLI name at install time |
| **Motion Canvas** | MIT | Vector explainer animation (2D, code-driven, diagram-heavy explainers) | `npm i @motion-canvas/core @motion-canvas/2d` | 2D only; no 3D |
| **Manim** | MIT | Math/science explainers (equations, graphs, precise programmatic animation) | `pip install manim` (+ ffmpeg, LaTeX for math text) | Slow render; LaTeX needed for full math |
| **Node-canvas** (built-in) | MIT (@napi-rs/canvas) | Termux/phone path; fallback when Remotion fails | `npm i @napi-rs/canvas` | 2D canvas only |
| **MoviePy/Pillow** (built-in) | MIT | Termux DRAFT renderer when canvas is unavailable | `pip install moviepy pillow` | Draft quality only |

## Picker rules (engine_picker.py)
1. **Math/science explainer** (equations, graphs) → Manim.
2. **Vector/diagram explainer** (no characters, clean 2D) → Motion Canvas.
3. **HTML/CSS/JS scene** (web UI mock, kinetic type) → HyperFrames.
4. **Character story reel** (default) → Remotion on PC, Node-canvas on Termux.
5. **Termux tier** → Node-canvas, else MoviePy draft. Remotion is never chosen on Termux.
6. **User override** — `project.json` `"engine"` set to a name wins over the picker.

## Verification status (section 22 — honest)
- Remotion: verified live in research (official `remotion-dev/skills` fetched OK). Installed + render-tested here only if `setup.sh` succeeds — see VERIFICATION.md.
- HyperFrames / Motion Canvas / Manim: **WIRED, not installed here.** Picker + install steps exist; the engines are NOT in this repo and NOT render-tested here. Install one and run `bash scripts/run.sh render` to verify before claiming it works.
- If an engine cannot be verified on your machine, the picker falls back to the built-in path and says so.
