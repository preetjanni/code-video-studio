# Spec presets — machine-readable (read before Phase 7)

Master: **~−14 LUFS integrated, true peak ≤ −1 dBTP** (YouTube normalises to ~−14; no platform publishes its own target).

## QUALITY RULE (section 21 — never below this)
- **Preferred:** 4K at 120 FPS. Reels: **2160×3840 vertical 4K 120fps**. Long-form: 3840×2160 4K 120fps.
- **Minimum (never below):** Full HD at 60 FPS. Reels: **1080×1920 60fps**. Long-form: 1920×1080 60fps.
- If the machine cannot do 4K 120 (Termux/phone, slow PC), fall back to FHD 60 — never to 30fps, never to 720p for a deliverable.
- **Codec:** H.264 + AAC. **Loudness:** −14 LUFS. **No black bars, no watermark, no pillarbox.**
- `check.mjs` FAILS the build below FHD 60 and WARNS below 4K 120. The CI smoke test renders 5 s at FHD 60 (a draft-length test, not a deliverable — the quality floor still applies).
- Set quality in `project.json`: `"quality": "4k120"` or `"quality": "fhd60"` (default `fhd60`; `4k120` on PC only).

## Presets

| Preset | Aspect | Resolution | fps | Codec | Bitrate | Audio | Max size | Max length |
|---|---|---|---|---|---|---|---|---|
| `reel-4k` | 9:16 | 2160×3840 | 120 | H.264 High, yuv420p, faststart | 20 Mbps VBR | AAC 48 kHz, 192 kbps | 300 MB (API) | 15 min (API); >3 min not recommended to new audiences |
| `reel-1080` | 9:16 | 1080×1920 | 60 | H.264 High, yuv420p, faststart | 8 Mbps VBR (12 @120fps) | AAC 48 kHz, 192 kbps | 300 MB (API) | 15 min (API); >3 min not recommended to new audiences |
| `short-1080` | 9:16 | 1080×1920 | 60 | H.264 High, yuv420p, faststart | 8 Mbps | AAC 48 kHz, 192 kbps | 256 GB | ≤3 min (longer = regular video) |
| `long-1080` | 16:9 | 1920×1080 | 60 | H.264 High, yuv420p, faststart | 8–12 Mbps | AAC 48 kHz, 384 kbps | 256 GB / 12 h | 12 h when verified |
| `long-4k` | 16:9 | 3840×2160 | 120 | H.264 High, yuv420p, faststart | 35–45 Mbps | AAC 48 kHz, 384 kbps | 256 GB / 12 h | 12 h when verified |
| `draft-720` | 9:16 | 720×1280 | 30 | H.264, CRF 23 | ~4 Mbps | AAC 128 kbps | — | drafts only (never a deliverable) |

## FFmpeg recipe (final)
```
-c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -r 60
-c:a aac -b:a 192k -ar 48000 -movflags +faststart
-af loudnorm=I=-14:TP=-1.5:LRA=11
```
Drafts: `-crf 23`, 720×1280, `-preset veryfast` (drafts only — never a deliverable).

## Safe zones (design rule, not optional)
- **Vertical video:** keep text/faces in the **central 1080×1350 band**. Top ~250 px and bottom ~450 px are covered by profile chrome, caption, sound attribution and the right-side action rail. Profile grid crops vertical to ~3:4.
- **16:9 thumbnails:** 1280×720, JPG/PNG, ≥640 px wide, ≤2 MB (app) / 50 MB (desktop). Keep faces/text central — bottom-right is covered by the duration badge (~20% wide), bottom edge by the progress bar. Check designs at feed size (~336 px wide), not full size.
- Shorts thumbnails auto-generate from a frame — design the first frame as a cover.

## Platform limits
- Reels caption ≤2,200 chars, 30 hashtags, 20 @mentions. Shorts title ≤100 chars, description ≤5,000 bytes. Long-form description ≤5,000 bytes.
- Shorts ≤3 min. Reels API 3 s–15 min. Phone-verified channel needed for >15-min videos and custom thumbnails.
- YouTube Data API: 10,000 units/day; `search.list` = 100 units; `videos.list` = 1 unit; 100 `videos.insert`/day in its own bucket (since 2026-06-01).
- ARM/H.265 warning: H.265 software encoding on ARM is ~10× slower than desktop — always use H.264 on Termux/phone.

## Captions
- Burned-in TikTok-style word-highlight captions (from WhisperX word timings) + sidecar `.srt`/`.vtt`.
- Devanagari font: **Noto Sans Devanagari** (bundle it — see `assets/fonts.md`). Max 20–25 chars/line vertical, 1–2 lines.
