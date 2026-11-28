#!/usr/bin/env python3
"""plan.py — Phase 0.5 plan validator. Scores project-plan.md and FAILS the
build if any score is below threshold. No frame renders before a passing plan.

Usage: python3 scripts/plan.py [project-plan.md]
Checks: hook strength, topic virality signals, character consistency,
scene continuity fields, music plan, QA checklist completeness.
Exit 0 = plan passes. Exit 1 = fix the plan first.
"""
import json
import re
import sys
from pathlib import Path

PLAN = Path(sys.argv[1] if len(sys.argv) > 1 else "project-plan.md")
THRESHOLDS = {"hook": 6, "topic": 5, "characters": 5, "continuity": 5, "music": 4, "qa": 6}
scores, problems, warnings = {}, [], []


def section(text, heading):
    m = re.search(rf"## \d+\. {re.escape(heading)}\b(.*?)(?=\n## \d+\.|\Z)", text, re.S)
    return m.group(1) if m else ""


def main():
    if not PLAN.exists():
        print(f"FAIL: {PLAN} does not exist — write the plan first (Phase 0.5).")
        return 1
    text = PLAN.read_text(encoding="utf-8")

    # --- Hook strength (0-10) ---
    hook = section(text, "Hook")
    h = 0
    if re.search(r"Hook line:\s*\S", hook):
        h += 4
    if re.search(r"Promise.*\S", hook):
        h += 3
    if re.search(r"Payoff.*\S", hook):
        h += 3
    if len(re.findall(r"[?¿!]", hook)) == 0:
        warnings.append("hook has no question/exclamation — a question hook usually travels better")
    scores["hook"] = h
    if h < THRESHOLDS["hook"]:
        problems.append(f"hook too weak ({h}/10): fill Hook line + Promise + Payoff")

    # --- Topic virality signals (0-10) ---
    topic = section(text, "Topic")
    t = 0
    if re.search(r"Topic:\s*\S", topic):
        t += 3
    if re.search(r"Trend evidence.*\S", topic):
        t += 4
    if re.search(r"Target audience:\s*\S", topic):
        t += 2
    if re.search(r"Length target.*\d", topic):
        t += 1
    scores["topic"] = t
    if t < THRESHOLDS["topic"]:
        problems.append(f"topic evidence weak ({t}/10): add trend evidence (view-velocity / gap)")

    # --- Characters (0-10) ---
    chars = section(text, "Characters")
    c = len([l for l in chars.splitlines() if re.match(r"- Character \d+:\s*\S", l.strip())])
    scores["characters"] = min(10, c * 5)
    if c == 0:
        problems.append("no characters listed in the plan")
    elif c > 3:
        warnings.append(f"{c} characters — the story test prefers <=3; check every beat is still visible")

    # --- Scene continuity fields (0-10) ---
    scenes = section(text, "Scene list")
    rows = [l for l in scenes.splitlines() if l.strip().startswith("|") and "---" not in l and l.count("|") >= 6]
    data_rows = [r for r in rows if not r.strip().startswith("| #")]
    cont = sum(1 for r in data_rows[1:] if "yes" in r.lower())
    scores["continuity"] = 10 if data_rows and cont == len(data_rows) - 1 else (5 if data_rows else 0)
    if not data_rows:
        problems.append("scene list is empty — list every scene with set/mood/camera/transition")
    elif cont != len(data_rows) - 1:
        problems.append("continuity column: every scene after the first must start where the previous ended ('yes')")

    # --- Music plan (0-10) ---
    music = section(text, "Music plan")
    m = 0
    if re.search(r"Mood per scene:\s*\S", music):
        m += 4
    if re.search(r"Licensed track search terms.*\S", music):
        m += 3
    if re.search(r"Different from last video\?.*yes", music, re.I):
        m += 3
    scores["music"] = m
    if m < THRESHOLDS["music"]:
        problems.append(f"music plan weak ({m}/10): mood per scene + licensed search terms + confirm it differs from the last video")

    # --- QA checklist (0-10) ---
    qa = section(text, "QA checklist")
    checked = len(re.findall(r"- \[x\]", qa, re.I))
    total = len(re.findall(r"- \[[ xX]\]", qa))
    scores["qa"] = round(10 * checked / max(total, 1))
    if scores["qa"] < THRESHOLDS["qa"]:
        problems.append(f"QA checklist only {checked}/{total} ticked — tick every item you will verify")

    # --- Plan review (five angles) ---
    review = section(text, "Plan review")
    angles = ["Viewer:", "Editor:", "Writer:", "Musician:", "Marketer:"]
    missing = [a for a in angles if not re.search(rf"^- {re.escape(a)}\s*\S", review, re.M)]
    if missing:
        problems.append("plan review incomplete — one line each for: " + ", ".join(missing))

    # --- Report ---
    total_score = sum(scores.values())
    print(f"plan score: {total_score}/60  " + "  ".join(f"{k}={v}" for k, v in scores.items()))
    for w in warnings:
        print("WARN: " + w)
    if problems:
        print("FAIL — fix the plan first:")
        for p in problems:
            print("  - " + p)
        return 1
    print("PLAN PASS — proceed to Phase 1.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
