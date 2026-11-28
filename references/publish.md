# Publish pack (read before Phase 9)

`python3 scripts/publish.py` generates `out/publish/` from `project.json` + `work/timeline.json` + `work/qa-report.md`.

## What the pack contains
- `title.txt` — ≤100 chars, hook-first, no clickbait that the video doesn't deliver.
- `description.txt` — first 2 lines = the hook + what happens; then chapters (long-form); then credits (music source + licence proof link).
- `hashtags.txt` — 10–15, researched (see trend radar), never more than 30 on Reels.
- `chapters.txt` — long-form only, `MM:SS Title` per scene.
- `pinned-comment.txt` — one question that invites replies.
- `publish-checklist.md` — pre-upload checks (QA PASS, captions present, thumbnail safe-zone, synthetic-media flag, music licence proof saved).
- `thumbnail-*.jpg` — N candidate frames scored by face presence / contrast / text legibility; export 1280×720 (16:9) + 1080×1920 cover with safe-zone overlay preview.

## A/B rubric (pick the winner from 720p drafts before the 1080p final)
Score 1–5 each: hook clarity in first 3 s, thumbnail legibility at feed size, caption readability, voice human-feel, music fit. Highest total wins. Ties → pick the one with the better hook.

## YouTube upload (optional, OAuth)
- Needs per-channel OAuth 2.0 (`youtube.upload` scope, offline refresh token). API keys can't upload; service accounts don't work (no channel).
- OAuth app in Testing → refresh tokens expire after 7 days, 100-user cap until verified.
- Schedule = `privacyStatus=private` + `publishAt`. Resumable upload for large files. Wait for `uploadStatus=processed`.
- Set the `containsSyntheticMedia` flag honestly for AI-voiced/animated content (check current policy at publish time).
- **Manual upload is the default.** The API is an optional step, never a promise.

## Instagram / TikTok
- No free direct upload from a skill. Manual upload, or their official APIs (Meta Graph API / TikTok Content Posting API, both with app review).
- Trending audio: add it *inside the app* after upload — the platform-sanctioned route. The skill flags this as a manual step, never automates it.

## Music licence proof
Keep the download link + licence certificate for every Pixabay/YT-Audio-Library track (Pixabay tracks can still get Content ID claims — the proof is your dispute evidence). Save it next to the track in `work/music/`.
