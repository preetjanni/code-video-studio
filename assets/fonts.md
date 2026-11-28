# Fonts — bundle, never rely on system fonts

## Noto Sans Devanagari (required for Hindi captions)
- **Download:** https://fonts.google.com/noto/specimen/Noto+Sans+Devanagari (OFL licence — free, commercial use allowed).
- **Install:** place `NotoSansDevanagari-Regular.ttf` (and `-Bold.ttf` if you use bold captions) in `assets/fonts/` in the project folder. The Remotion template and `render_termux.py` load it from there; the Canvas renderer registers it via `@napi-rs/canvas` `registerFont`.
- **Why bundled:** a missing Devanagari font renders tofu boxes (empty squares) instead of Hindi text. System fonts differ across machines and break pixel-identical renders — pin the font file and its version in `skills-lock.json`.
- **Alternative:** Tiro Devanagari Hindi (also OFL, more calligraphic — better for titles, worse for small captions).

## Latin fallback
- Inter or system sans for Latin text (hashtags in the publish pack only — never burned into the video; the video has NO on-screen text).
