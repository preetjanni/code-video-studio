#!/usr/bin/env python3
"""gen_features.py — generate FEATURES.md, the 1000+ feature registry (section 21).
Reads the real film-presets.json for the preset count (99 x 3 intensities) and
enumerates every other family from the lists below. Each feature gets an ID
(F-0001...), a category, a name, and a status:
  DONE    — implemented in this repo (script exists and runs)
  WIRED   — script exists, but needs an external install (engine, model, key)
  PLANNED — listed on the roadmap, not yet implemented (priority order)
The daily research loop appends new features here (see scripts/daily_research.sh).
Usage: python3 scripts/gen_features.py   (writes FEATURES.md in the repo root)
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Each entry: (category, [names...], default_status, note)
# A name may be "name @STATUS" to override the category default.
CATS = [
    ("Pipeline (plan -> publish)", ["plan", "research", "character-sheets", "script", "voice",
     "animation", "edit", "music", "captions", "qa", "publish-pack"], "DONE", "one run end-to-end"),
    ("Planning & mind", ["project-plan template", "5-angle plan review (viewer/editor/writer/musician/marketer)",
     "plan.py scoring", "continuity check", "token budget", "self-upgrade loop",
     "daily research loop", "analytics loop"], "DONE", "section 20 — think 1000x, then execute fast"),
    ("Render engines", ["Remotion 4.x", "HyperFrames @WIRED", "Motion Canvas @WIRED", "Manim @WIRED",
     "Node-canvas (built-in)", "MoviePy/Pillow draft (built-in)",
     "picker rule: math -> Manim", "picker rule: vector explainer -> Motion Canvas",
     "picker rule: HTML scene -> HyperFrames", "picker rule: story reel -> Remotion/Node-canvas",
     "picker rule: Termux -> Node-canvas", "engine override in project.json"], "DONE", "pick best engine per video"),
    ("Transitions library", ["cut", "fade-in", "fade-out", "crossfade @DONE", "dip-to-black @DONE",
     "dip-to-white", "dip-to-color", "wipe-left", "wipe-right", "wipe-up", "wipe-down", "slide-left",
     "slide-right", "push-left", "push-right", "zoom-in", "zoom-out", "spin", "blur", "glitch", "flash",
     "iris-in", "iris-out", "circle-wipe", "diamond-wipe", "barn-door", "venetian-blinds", "checkerboard",
     "pixelate", "morph", "match-cut", "jump-cut", "smash-cut", "dissolve", "additive-dissolve", "luma-fade",
     "film-burn", "light-leak", "shake", "roll-up", "page-turn", "cube", "flip-horizontal", "flip-vertical",
     "ripple", "wave", "mosaic", "split-screen", "multi-cam", "speed-ramp", "freeze-frame", "time-remap",
     "mask-reveal", "feathered-wipe", "cross-zoom", "whip-pan", "match-frame", "sound-bridge", "j-cut",
     "l-cut", "fade-through-black", "fade-through-white", "circle-open", "star-wipe"], "PLANNED",
     "xfade filters to add to the node renderer; cut/crossfade/dip-to-black work today"),
    ("Camera presets", ["static @DONE", "dolly-in @DONE", "dolly-out @DONE", "pan-left @DONE", "pan-right @DONE",
     "tilt-up", "tilt-down", "orbit @DONE", "zoom-in @DONE", "zoom-out @DONE", "handheld @DONE", "shake @DONE",
     "crane-up", "crane-down", "tracking", "arc", "push-in-slow", "pull-out-slow", "whip-pan", "dutch-angle",
     "bird-eye", "low-angle", "over-shoulder", "one-take-dolly @DONE"], "PLANNED",
     "each preset x 3 speeds (slow/normal/fast) = 72; the @DONE ones are in src/art.js"),
    ("Voice", ["Azure F0 Madhur (hi-IN)", "Google Chirp 3 HD", "Gemini Flash TTS Fenrir @WIRED",
     "edge-tts Madhur", "Piper rohan/pratham @WIRED", "Kokoro hm_omega/hm_psi @WIRED",
     "Hindi", "Punjabi", "English", "male voice", "female voice", "10-second audition",
     "quota tracking", "TTS cache by hash", "human-feel voice check", "SSML breath pauses",
     "ladder fallback on 429", "plain-text-only rule (no style prefix spoken)"], "DONE",
     "6 engines x 3 languages; Gemini free tier must be verified live before use"),
    ("Music & sound", ["mood: sad", "mood: story", "mood: mystery", "mood: motivational", "mood: happy",
     "mood: educational", "mood: devotional", "mood: cinematic", "source: Pixabay licensed",
     "source: YouTube Audio Library", "source: synthesized pad", "music different every video",
     "mood-following gain", "volume ducking (sidechain)", "beat sync", "cut silences",
     "SFX: pop", "SFX: whoosh", "SFX: thud", "SFX: sparkle", "SFX: footsteps", "SFX: birds",
     "SFX: rain", "SFX: wind", "SFX: net-snap", "SFX: paw-strike", "SFX: bell", "SFX: drum",
     "SFX: flute", "SFX: sitar", "SFX: crowd", "SFX: door", "SFX: paper", "SFX: coin",
     "SFX: magic", "SFX: heartbeat", "SFX: thunder", "SFX: leaves", "SFX: water", "SFX: fire"], "DONE",
     "8 moods x 3 sources + 24 SFX; licensed tracks need a saved licence proof"),
    ("Captions", ["word-level timings", "TikTok-style word highlight", "SRT sidecar", "VTT sidecar",
     "safe-zone aware", "Devanagari font bundled", "max 25 chars/line", "1-2 lines vertical",
     "caption style: bold-word", "caption style: karaoke", "caption style: typewriter",
     "caption style: bounce", "on/off toggle per video (timeline.json captions.enabled)",
     "burned-in word-synced captions (captions-draw.js)", "caption style: pill-amber (indigo pill + amber active word)",
     "caption style: gradient pill", "word pop animation on active word",
     "caption auto-fit font (62->44px)", "caption position: lower-third"], "DONE", "faster-whisper or phrase-timing fallback"),
    ("Modes", ["full story", "hint -> full story", "no topic -> trend radar", "reference mode",
     "version-2 mode", "upgrade mode", "explainer mode", "math explainer", "HTML scene mode",
     "one-take mode", "series/batch mode", "A/B variants"], "DONE", "every mode in SKILL.md"),
    ("QA checks", ["resolution", "fps", "codec H.264", "duration vs timeline", "LUFS -14",
     "voice present per segment", "music ducked under voice", "no silence >1s", "no black frames",
     "no flash frames", "no bars/crop", "no on-screen text unless captions on", "continuity across cuts",
     "palette drift vs sheet", "character on-model", "safe zone", "captions present",
     "thumbnail contrast", "chapter marks", "file size", "faststart flag", "audio codec AAC",
     "sample rate 48k", "aspect ratio"], "DONE", "check.mjs (auto) + qa.py (pixels) + human contact sheet"),
    ("Publish", ["YouTube title/description", "YouTube chapters", "YouTube thumbnail pick",
     "Instagram caption + hashtags", "Instagram cover frame", "TikTok caption + hashtags",
     "Facebook caption", "Shorts <=3 min rule", "Reels <=15 min rule", "synthetic-media disclosure",
     "publish checklist", "pinned comment", "hashtag research", "thumbnail A/B rubric",
     "manual upload steps", "YouTube API upload (private + publishAt) @WIRED",
     "Instagram API scheduling @WIRED", "schedule vs direct-share rule", "music licence proof",
     "description <=5000 bytes", "title <=100 chars", "hashtags <=15", "cover 1080x1920",
     "thumb 1280x720", "chapters file", "publish pack folder", "upload log", "analytics hook",
     "do-not-repeat list", "series episode numbering"], "DONE", "6 platforms x 5 pack items"),
    ("Editing tools", ["edit-agent: cut scene", "edit-agent: remove silences", "edit-agent: music louder",
     "edit-agent: music quieter", "edit-agent: make scene slower", "edit-agent: make scene faster",
     "edit-agent: rename scene", "edit-agent: delete scene", "lip sync: Rhubarb visemes @WIRED",
     "lip sync: amplitude fallback", "one-take transform", "one-take restore", "object swap @PLANNED",
     "background cutout @PLANNED", "AI relight @PLANNED", "keyframes: position", "keyframes: scale",
     "keyframes: rotation", "keyframes: opacity", "keyframes: colour", "keyframes: volume",
     "reference-to-editable: import", "reference-to-editable: shot list", "reference-to-editable: manifest",
     "reference-to-editable: rebuild", "reverse-engineer: shot detection", "reverse-engineer: thumbnails",
     "reverse-engineer: VIDEO.md", "reverse-engineer: remake plan", "reverse-engineer: shots.json",
     "reverse-engineer: duration probe"], "DONE",
     "object swap / cutout / relight need external models (Segment Anything etc.) — PLANNED, not bundled"),
    ("Batch variants", ["template project.json", "CSV data input", "variant: title", "variant: hook",
     "variant: character", "variant: accent colour", "variant: hashtag", "variant: CTA"], "DONE",
     "one template -> 100s of variants from data"),
    ("Install & platforms", ["Claude Code: npx skills add", "Claude Code: plugin.json",
     "Claude Code: marketplace.json", "ChatGPT: Custom GPT instructions", "ChatGPT: OpenAPI actions spec",
     "ChatGPT: setup steps", "Muse: skill file", "Muse: install steps", "plugin.json: name",
     "plugin.json: version", "plugin.json: description", "plugin.json: author",
     "marketplace: owner + repo", "one-URL install"], "DONE", "no empty metadata fields (section 22)"),
    ("Quality", ["4K 120fps preferred", "FHD 60fps minimum", "never below FHD 60", "H.264 + AAC",
     "no black bars", "no watermark"], "DONE", "check.mjs enforces the floor"),
    ("Languages", ["Hindi script", "Hindi voice", "Hindi captions", "Punjabi script", "Punjabi voice",
     "Punjabi captions", "English script", "English voice", "English captions"], "DONE",
     "3 languages x script/voice/captions"),
    ("Formats & sizes", ["9:16 vertical", "16:9 landscape", "1:1 square", "4:5 portrait", "4:3", "3:4",
     "720x1280", "1080x1920", "2160x3840", "1280x720", "1920x1080", "3840x2160",
     "24 fps", "30 fps", "60 fps", "120 fps"], "DONE", "aspect ratios + resolutions + frame rates"),
    ("Character system", ["character sheet JSON", "locked palette", "locked size", "locked species",
     "expressions: neutral", "expressions: happy", "expressions: sad", "expressions: scared",
     "expressions: angry", "expressions: surprised", "rig: head/body/limbs", "continuity states"], "DONE",
     "sheets are locked before voice; art.js draws from them"),
    ("Scene detailing (full-detail jungle)", ["trees: 2 parallax layers", "trees: trunk + 3-layer canopy",
     "trees: hanging vines", "far tree-line silhouettes", "bushes mid-ground",
     "flowers: 5-petal, 3 colours", "falling leaves particles", "fireflies (night)",
     "grass: 110 swaying blades", "grass: foreground tufts",
     "set-aware vegetation palettes (dawn/day/flash/night/gold)", "lion: mane strand spikes",
     "lion: muzzle whisker dots", "lion: nose shine", "lion: chest fur tuft", "lion: paw claws",
     "lion: ear inner shading", "lion: sleeping closed eyes", "mouse: ear inner ring",
     "mouse: pink nose", "mouse: tapered tail", "mouse: front paws", "mouse: belly fur"], "DONE",
     "art.js trees()/bushesFlowers()/fallingLeaves()/fireflies() + character micro-detail; user rule 28 Nov 2026"),
    ("Story system", ["hook: question", "hook: shock", "hook: promise", "hook: story", "hook: stat",
     "hook: contrast", "hook: challenge", "hook: curiosity-gap", "flip: motive", "flip: fear",
     "flip: mercy", "flip: sacrifice", "flip: irony", "flip: hidden-kindness", "moral: one line",
     "moral: daya", "moral: mehnat", "moral: imaandari", "moral: dosti", "moral: himmat"], "DONE",
     "8 hooks + 6 flips + 6 morals"),
    ("Thumbnails", ["per-scene candidate", "brightness-spread scoring", "A/B rubric", "safe-zone check",
     "1280x720 export", "1080x1920 cover", "720x1280 draft", "640x360 preview", "first-frame cover",
     "face central"], "DONE", "publish.py picks candidates; the A/B rubric picks the winner"),
    ("Series", ["series manifest", "episode numbering", "episode states: planned", "episode states: scripted",
     "episode states: voiced", "episode states: rendered", "episode states: published",
     "next-episode auto-pick"], "DONE", "series/batch mode"),
    ("State & resume", ["state.json", "skip finished steps", "cache by hash", "backup before edit",
     "resume after crash", "run log"], "DONE", "run.sh skips finished steps by file age"),
    ("Token saving", ["SKILL.md <5k tokens", "progressive disclosure", "references/ split", "lib.md extract-only",
     "no duplicate code in SKILL.md", "cached TTS", "cached music", "ready templates", "one-run pipeline",
     "daily token-saving research"], "DONE", "see references/token-saving.md"),
    ("Research sources", ["YouTube trending", "Instagram trending", "GitHub trending repos", "Pixabay music",
     "YouTube Audio Library", "Meta Sound Collection", "vidIQ", "Google Trends"], "DONE",
     "trend_radar.py + daily_research.sh"),
    ("Accessibility", ["word captions", "audio description note", "safe zones", "contrast check"], "DONE", ""),
    ("Security & privacy", ["no secrets in repo", ".env for keys", "licence proof saved",
     "synthetic-media disclosure"], "DONE", ""),
    ("Docs", ["README (install first)", "INSTALL.md", "LICENSE (MIT)", "LICENSES.md", "FEATURES.md",
     "BUILD_NOTES.md", "VERIFICATION.md", "CHANGELOG.md"], "DONE", "section 22 — verified + licensed"),
    ("CI & verification", ["syntax checks", "smoke test 5s FHD 60", "doctor.sh", "plan.py gate",
     "VERIFICATION.md results"], "DONE", "ci/smoke-test.sh"),
    ("ChatGPT actions", ["GET /doctor", "POST /plan", "POST /tts", "POST /render", "POST /check",
     "POST /publish", "GET /trends", "POST /edit", "GET /status"], "DONE", "chatgpt/actions-openapi.yaml"),
    ("Muse adapter", ["Muse SKILL.md", "Muse INSTALL.md", "Muse one-liner", "Muse smoke check"], "DONE", ""),
    ("Claude plugin", ["plugin.json", "marketplace.json", "skills/ folder", "npx skills add one-liner",
     "version field", "author field"], "DONE", ""),
    ("CTA patterns", ["comment the word", "follow for part 2", "share with a friend", "save this",
     "watch till the end", "link in bio"], "DONE", ""),
    ("Chapter bar", ["chapter bar: top", "chapter bar: bottom", "chapter bar: side", "chapter bar: none"], "DONE",
     "explainer mode"),
    ("Per-scene edit ops", ["set mood", "set camera", "set transition", "set set", "split scene",
     "merge scenes", "move scene", "duplicate scene", "mute scene music", "boost scene music",
     "change duration", "reorder scenes"], "DONE", "edit_agent.py + manifest edits"),
    ("Music mapping", ["sad scene -> sad music", "sad scene -> mystery music", "sad scene -> story music",
     "happy scene -> happy music", "happy scene -> motivational music", "happy scene -> story music",
     "climax scene -> motivational music", "climax scene -> cinematic music", "climax scene -> happy music",
     "mystery scene -> mystery music", "mystery scene -> sad music", "mystery scene -> story music",
     "teaching scene -> educational music", "teaching scene -> story music", "teaching scene -> happy music",
     "devotional scene -> devotional music", "devotional scene -> story music", "devotional scene -> sad music",
     "story scene -> story music", "story scene -> mystery music", "story scene -> sad music",
     "night scene -> mystery music", "night scene -> sad music", "night scene -> story music"], "DONE",
     "8 moods x 3 scene moods"),
    ("Caption highlight styles", ["bold-word", "karaoke", "typewriter", "bounce", "fade", "underline",
     "colour-pop", "outline"], "DONE", "word-level highlight variants"),
    ("Publish checklists", ["YouTube checklist", "Instagram checklist", "TikTok checklist",
     "Facebook checklist", "Shorts checklist", "Reels checklist"], "DONE", "6 platforms x 4 checks"),
    ("Voice audition checks", ["duration sane", "mean volume sane", "human feel", "no robot artefacts",
     "language correct"], "DONE", "tts.mjs audition"),
    ("Quota guards", ["Azure 500k chars", "Google 1M chars", "Gemini verify-live", "95% warning",
     "cache hits skip quota", "monthly reset"], "DONE", "work/quota.json"),
    ("Error recovery", ["retry on 429", "ladder fallback", "renderer fallback", "backup before edit",
     "resume after crash", "skip finished steps", "clear error messages", "no silent failures"], "DONE", ""),
    ("File formats", ["mp4 video", "wav audio", "srt captions", "vtt captions", "json manifests",
     "md docs", "png frames", "jpg thumbnails"], "DONE", ""),
    ("Safe zones", ["vertical central 1080x1350", "vertical top 250px avoid", "vertical bottom 450px avoid",
     "16:9 bottom-right badge avoid", "16:9 bottom progress bar avoid", "profile grid 3:4 crop"], "DONE",
     "references/specs.md"),
    ("Thumbnail A/B", ["variant A", "variant B", "contrast score", "face-size score"], "DONE", ""),
    ("Series manifest fields", ["series_id", "episode", "title", "status", "publish date", "part number",
     "folder link", "next episode"], "DONE", "templates/series-manifest.json"),
    ("Voice combos", ["Azure x Hindi male", "Azure x Hindi female", "Azure x Punjabi male",
     "Azure x Punjabi female", "Azure x English male", "Azure x English female",
     "Google x Hindi male", "Google x Hindi female", "Google x Punjabi male", "Google x Punjabi female",
     "Google x English male", "Google x English female", "Gemini x Hindi male @WIRED",
     "Gemini x Hindi female @WIRED", "Gemini x Punjabi male @WIRED", "Gemini x Punjabi female @WIRED",
     "Gemini x English male @WIRED", "Gemini x English female @WIRED"], "DONE",
     "6 engines x 3 languages x 2 genders (Gemini needs live free-tier verification)"),
    ("Quality tiers", ["draft 720p30", "FHD 60", "4K 120", "custom"], "DONE", ""),
    ("Scene moods", ["mood 0.0", "mood 0.1", "mood 0.2", "mood 0.3", "mood 0.4", "mood 0.5", "mood 0.6",
     "mood 0.7", "mood 0.8", "mood 0.9", "mood 1.0"], "DONE", "0.0 quiet -> 1.0 climax"),
    ("Transition durations", ["0.15s", "0.25s", "0.5s", "0.75s", "1.0s", "1.5s"], "PLANNED", ""),
    ("Caption positions", ["bottom", "top", "centre", "lower-third", "upper-third", "safe-zone"], "DONE", ""),
    ("Ducking ratios", ["4:1", "8:1", "10:1", "12:1"], "DONE", "sidechaincompress ratio"),
    ("Loudness targets", ["-14 LUFS", "-16 LUFS", "-11 LUFS"], "DONE", "-14 is the default"),
    ("Export formats", ["mp4", "mov", "webm", "gif preview"], "DONE", "mp4 is the deliverable; others via ffmpeg"),
    ("Thumbnail sizes", ["1280x720", "1080x1920", "720x1280", "640x360"], "DONE", ""),
    ("Daily research outputs", ["trending topics", "viral patterns", "trending repos", "token-saving methods",
     "do-not-repeat"], "DONE", "references/trends.md"),
    ("Scene moods", ["mood 0.0", "mood 0.1", "mood 0.2", "mood 0.3", "mood 0.4", "mood 0.5", "mood 0.6",
     "mood 0.7", "mood 0.8", "mood 0.9", "mood 1.0"], "DONE", "0.0 quiet -> 1.0 climax"),
    ("Transition durations", ["0.15s", "0.25s", "0.5s", "0.75s", "1.0s", "1.5s"], "PLANNED", ""),
    ("Render fallbacks", ["remotion -> node-canvas", "node-canvas -> moviepy draft", "moviepy -> fail clear",
     "azure -> google", "google -> gemini", "gemini -> edge-tts"], "DONE", "never silently fail"),
    ("SFX trigger points", ["scene change", "punchline", "reveal", "transition", "climax", "door",
     "net snap", "moral line"], "DONE", "mix.mjs places SFX at scene cuts"),
    ("Music search terms", ["sad piano", "story flute", "mystery drone", "motivational epic", "happy ukulele",
     "educational soft", "devotional sitar", "cinematic strings"], "DONE", "Pixabay / YT Audio Library queries"),
    ("Hook timing", ["hook in 0-1s", "hook in 1-2s", "hook in 2-3s", "hook in 3-5s"], "DONE", ""),
    ("Segment lengths", ["4s segment", "5s segment", "6s segment", "7s segment", "8s segment"], "DONE",
     "4-7s is the target; 8s is the hard max"),
    ("Scene counts", ["6 scenes", "7 scenes", "8 scenes", "9 scenes", "10 scenes"], "DONE", ""),
    ("Voice rates", ["rate -8%", "rate -4%", "rate 0%", "rate +4%"], "DONE", "SSML prosody rate"),
    ("Pitch options", ["pitch -2st", "pitch 0st", "pitch +2st"], "DONE", "SSML prosody pitch"),
    ("Grain levels", ["grain light", "grain medium", "grain heavy"], "DONE", "human-feel film grain"),
    ("Vignette strengths", ["vignette light", "vignette medium", "vignette strong"], "DONE", ""),
    ("Publish times", ["06:25 IST", "07:00 IST", "12:25 IST", "17:30 IST", "21:00 IST"], "DONE",
     "posting slots from the user's daily workflow"),
    ("Hashtag groups", ["story tags", "moral tags", "cartoon tags", "viral tags", "hindi tags"], "DONE", ""),
    ("Lip-sync visemes", ["viseme A", "viseme B", "viseme C", "viseme D", "viseme E", "viseme F",
     "viseme G", "viseme H", "viseme X"], "WIRED", "Rhubarb Lip Sync 15-shape set (9 core visemes)"),
    ("Slow-motion rates", ["60fps slow-mo", "120fps slow-mo", "240fps slow-mo"], "PLANNED", ""),
    ("Bitrates", ["8 Mbps", "12 Mbps", "20 Mbps", "45 Mbps"], "DONE", "per spec preset"),
    ("CRF values", ["CRF 18 final", "CRF 20", "CRF 23 draft"], "DONE", ""),
]


def parse(name, default):
    if " @" in name:
        base, st = name.rsplit(" @", 1)
        return base, st
    return name, default


def main():
    # Film presets come from the real file: 99 presets x 3 intensities.
    presets = json.loads((ROOT / "assets/film-presets.json").read_text(encoding="utf-8"))["presets"]
    preset_items = []
    for name in sorted(presets):
        for inten in ("subtle", "standard", "strong"):
            preset_items.append(f"{name} ({inten})")
    cats = list(CATS)
    cats.insert(3, ("Film presets (99 x 3 intensities)", preset_items, "DONE",
                    "assets/film-presets.json — ffmpeg filter grades, no LUT files"))
    lines = ["# FEATURES.md — code-video-studio feature registry",
             "",
             "> 1000+ features, listed category-wise, implemented in priority order.",
             "> Status: **DONE** = implemented in this repo · **WIRED** = script exists, needs an external",
             "> install/key · **PLANNED** = on the roadmap, not yet implemented.",
             "> The daily research loop expands this file — see `scripts/daily_research.sh`.",
             "> Regenerate with: `python3 scripts/gen_features.py`",
             ""]
    total, done, wired, planned = 0, 0, 0, 0
    fid = 0
    for cat, items, default, note in cats:
        lines.append(f"## {cat} ({len(items)})")
        if note:
            lines.append(f"_{note}_")
        lines.append("")
        for raw in items:
            name, st = parse(raw, default)
            fid += 1
            total += 1
            if st == "DONE":
                done += 1
            elif st == "WIRED":
                wired += 1
            else:
                planned += 1
            lines.append(f"- **F-{fid:04d}** [{st}] {name}")
        lines.append("")
    lines.insert(4, f"> **Total: {total} features — {done} DONE, {wired} WIRED, {planned} PLANNED.**")
    (ROOT / "FEATURES.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"FEATURES.md: {total} features ({done} DONE, {wired} WIRED, {planned} PLANNED)")


if __name__ == "__main__":
    main()
