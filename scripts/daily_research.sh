#!/usr/bin/env bash
# daily_research.sh — the daily research loop (Phase 12).
# Researches trending topics + viral videos + trending GitHub repos +
# token-saving methods, then appends one dated entry to references/trends.md.
# Usage: bash scripts/daily_research.sh [--full]
#   --full also runs python3 scripts/trend_radar.py (needs YOUTUBE_API_KEY or yt-dlp).
# Without a key it uses keyless yt-dlp search + github.com/trending (curl).
set -u
cd "$(dirname "$0")/.."
TODAY=$(date +%Y-%m-%d)
TRENDS=references/trends.md
echo "== daily research $TODAY =="
mkdir -p references work
# 1. Trend radar (YouTube API if keyed, else yt-dlp keyless)
if [ "${1:-}" = "--full" ]; then
  python3 scripts/trend_radar.py --out "work/trends-$TODAY.json" || echo "trend radar failed (offline?) — keeping yesterday's trends"
fi
# 2. Trending GitHub repos (no key needed)
echo "-- trending GitHub repos (video-generation / remotion / tts) --"
curl -s --max-time 20 "https://github.com/trending?since=daily" -H "Accept: text/html" \
  | grep -oE 'href="/[^"]+?/[^"]+?"' | sort -u | head -20 > "work/gh-trending-$TODAY.txt" \
  || echo "github trending fetch failed (offline?)"
head -20 "work/gh-trending-$TODAY.txt" 2>/dev/null || true
# 3. Token-saving research reminder (re-read references/token-saving.md, apply anything new)
echo "-- token-saving: re-read references/token-saving.md; if a new method was found, add it there --"
# 4. Append a dated entry skeleton (the agent fills in findings before committing)
if ! grep -q "^## $TODAY" "$TRENDS" 2>/dev/null; then
  cat >> "$TRENDS" <<EOF

## $TODAY (auto-research — fill in findings, then commit)
- **Trending topics:**
- **Viral patterns:**
- **Trending GitHub repos:**
- **Token-saving (new):**
- **Do-not-repeat:**
EOF
  echo "appended dated entry to $TRENDS — fill it in, then: git add + commit + push"
else
  echo "entry for $TODAY already exists in $TRENDS"
fi
echo "done. Next: review the entry, build anything useful into the skill, bump CHANGELOG.md."
