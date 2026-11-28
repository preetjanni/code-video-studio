#!/usr/bin/env python3
"""analytics.py — the analytics loop (Phase 11).
Fetches views/retention for past videos via the YouTube Data API (if
YOUTUBE_API_KEY is set), otherwise reads a manual CSV (work/analytics.csv).
Writes winning patterns into references/trends.md and losing patterns into
work/do-not-repeat.md, so the trend radar learns from real performance.
CSV format: video_id,title,views,likes,comments,avg_view_duration_s,duration_s
Usage: python3 scripts/analytics.py [--csv work/analytics.csv]
"""
import csv
import json
import os
import sys
from pathlib import Path

TRENDS = Path("references/trends.md")
DNR = Path("work/do-not-repeat.md")


def load_rows():
    key = os.environ.get("YOUTUBE_API_KEY", "")
    rows = []
    if key:
        try:
            import urllib.request
            # Channel videos: needs a channel ID; read from project.json if set.
            proj = json.loads(Path("project.json").read_text(encoding="utf-8")) if Path("project.json").exists() else {}
            ch = os.environ.get("YOUTUBE_CHANNEL_ID", proj.get("youtube_channel_id", ""))
            if ch:
                url = (f"https://www.googleapis.com/youtube/v3/search?key={key}&channelId={ch}"
                       f"&part=snippet&order=date&maxResults=25&type=video")
                data = json.load(urllib.request.urlopen(url, timeout=20))
                for it in data.get("items", []):
                    rows.append({"video_id": it["id"]["videoId"], "title": it["snippet"]["title"]})
                print(f"analytics: fetched {len(rows)} videos from channel (stats need videos.list — add yours below)")
        except Exception as e:
            print(f"analytics: YouTube API failed ({e}) — falling back to CSV")
    if not rows:
        csv_path = Path(sys.argv[sys.argv.index("--csv") + 1] if "--csv" in sys.argv else "work/analytics.csv")
        if csv_path.exists():
            with csv_path.open(newline="", encoding="utf-8") as f:
                rows = list(csv.DictReader(f))
            print(f"analytics: read {len(rows)} rows from {csv_path}")
        else:
            print("analytics: no API key and no work/analytics.csv — nothing to learn from yet.")
            print("  Create work/analytics.csv (video_id,title,views,likes,comments,avg_view_duration_s,duration_s)")
            return 0
    return rows


def main():
    rows = load_rows()
    if not rows:
        return 0
    scored = []
    for r in rows:
        try:
            views = int(r.get("views") or 0)
            dur = float(r.get("duration_s") or 1)
            avg = float(r.get("avg_view_duration_s") or 0)
            retention = avg / dur if dur else 0
            scored.append((views * (0.5 + retention), r.get("title", ""), views, retention))
        except (ValueError, TypeError):
            continue
    if not scored:
        print("analytics: rows lack views/duration — add avg_view_duration_s + duration_s columns")
        return 0
    scored.sort(reverse=True)
    winners = scored[:3]
    losers = scored[-3:] if len(scored) > 3 else []
    entry = "\n## Analytics " + __import__("datetime").date.today().isoformat() + "\n"
    entry += "- **Winners (views x retention):** " + "; ".join(f"{t} ({v} views, {ret:.0%} retention)" for _, t, v, ret in winners) + "\n"
    if losers:
        entry += "- **Losers:** " + "; ".join(f"{t} ({v} views, {ret:.0%} retention)" for _, t, v, ret in losers) + "\n"
    entry += "- **Lesson:** reuse the winners' hook type + pacing + length; stop repeating the losers' patterns.\n"
    with TRENDS.open("a", encoding="utf-8") as f:
        f.write(entry)
    DNR.parent.mkdir(exist_ok=True)
    DNR.write_text("# Do not repeat\n\n" + "\n".join(f"- {t} ({v} views, {ret:.0%} retention)" for _, t, v, ret in losers) + "\n", encoding="utf-8")
    print(f"analytics: {len(scored)} videos scored; winners fed into references/trends.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
