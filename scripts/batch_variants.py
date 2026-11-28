#!/usr/bin/env python3
"""batch_variants.py — batch/personalized variants (section 21).
One template project.json + one data CSV -> N variant project folders.
Each CSV row is one variant: name, title, hook, character name, colour, etc.
Usage: python3 scripts/batch_variants.py variants.csv [--out variants/]
CSV columns (any subset): variant,title,hook,character,accent_color,hashtag,cta
"""
import csv
import json
import sys
from pathlib import Path

CSV = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("variants.csv")
OUT = Path(sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else "variants")
TEMPLATE = Path("templates/project.json")


def main():
    if not CSV.exists():
        print(f"batch_variants: {CSV} not found. Example CSV:")
        print("variant,title,hook,character,accent_color,hashtag,cta")
        print("v1,शेर और चूहा — भाग 1,क्या शेर चूहे को खा जाएगा?,शेर,#d99a35,#HindiKahani,Follow karo")
        return 1
    template = json.loads(TEMPLATE.read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader(CSV.open(newline="", encoding="utf-8")))
    for row in rows:
        name = (row.get("variant") or "v1").strip()
        proj = json.loads(json.dumps(template))
        proj["title"] = row.get("title") or proj["title"]
        proj["description"] = (row.get("hook") or "") + " | CTA: " + (row.get("cta") or "")
        if row.get("hashtag"):
            proj["hashtags"] = [row["hashtag"]]
        if row.get("accent_color"):
            proj["accent_color"] = row["accent_color"]
        if row.get("character"):
            proj["main_character"] = row["character"]
        d = OUT / name
        d.mkdir(exist_ok=True)
        (d / "project.json").write_text(json.dumps(proj, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"  variant {name} -> {d}/project.json")
    print(f"batch_variants: {len(rows)} variants -> {OUT}/")
    print("  render each with: cd variants/<name> && bash ../../scripts/run.sh all")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
