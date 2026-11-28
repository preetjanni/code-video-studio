#!/usr/bin/env python3
"""trend_radar.py — trend radar (Phase 1): rank topics by view-velocity.
YouTube Data API (10k units/day) if YOUTUBE_API_KEY is set, else keyless
yt-dlp search. Never trust a topic from one source — check at least two.
Usage: python3 scripts/trend_radar.py [--query "hindi kahani"] [--out work/trends-YYYY-MM-DD.json]
"""
import json
import os
import subprocess
import sys
from datetime import date
from pathlib import Path

QUERY = "hindi kahani moral story 3d cartoon"
if "--query" in sys.argv:
    QUERY = sys.argv[sys.argv.index("--query") + 1]
OUT = Path(sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else f"work/trends-{date.today()}.json")
KEY = os.environ.get("YOUTUBE_API_KEY", "")


def via_api():
    import urllib.request
    url = ("https://www.googleapis.com/youtube/v3/search?key=" + KEY +
           "&part=snippet&order=viewCount&type=video&maxResults=25&publishedAfter=2026-11-21T00:00:00Z&q=" +
           QUERY.replace(" ", "%20"))
    data = json.load(urllib.request.urlopen(url, timeout=20))
    ids = ",".join(it["id"]["videoId"] for it in data.get("items", []))
    if not ids:
        return []
    url2 = ("https://www.googleapis.com/youtube/v3/videos?key=" + KEY +
            "&part=statistics,snippet&id=" + ids)
    data2 = json.load(urllib.request.urlopen(url2, timeout=20))
    rows = []
    for it in data2.get("items", []):
        st = it["statistics"]
        rows.append({"title": it["snippet"]["title"], "channel": it["snippet"]["channelTitle"],
                     "views": int(st.get("viewCount", 0)), "likes": int(st.get("likeCount", 0)),
                     "video_id": it["id"]})
    return rows


def via_ytdlp():
    r = subprocess.run(["yt-dlp", "--flat-playlist", "--dump-single-json",
                        f"ytsearch25:{QUERY}"], capture_output=True, text=True, timeout=60)
    if r.returncode:
        raise RuntimeError("yt-dlp search failed: " + r.stderr[:200])
    data = json.loads(r.stdout)
    return [{"title": e.get("title", ""), "channel": e.get("channel", ""),
             "views": int(e.get("view_count") or 0), "likes": 0,
             "video_id": e.get("id", "")} for e in data.get("entries", [])]


def main():
    try:
        rows = via_api() if KEY else via_ytdlp()
        source = "youtube-api" if KEY else "yt-dlp-keyless"
    except Exception as e:
        print(f"trend_radar: {e} — no trend data; use references/trends.md as-is")
        return 1
    # View-velocity proxy: views (recency filter is in the query). Sort, keep top 10.
    rows.sort(key=lambda r: r["views"], reverse=True)
    top = rows[:10]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({"query": QUERY, "source": source, "date": str(date.today()),
                               "topics": top}, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"trend_radar: {len(top)} topics ({source}) -> {OUT}")
    for r in top[:5]:
        print(f"  {r['views']:>9,} views  {r['title'][:70]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
