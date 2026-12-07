#!/usr/bin/env python3
"""Where a workflow run's time went: one row per agent (label, start, end, minutes) and the tool time by activity.

usage: python3 scripts/wf-profile.py <workflow transcript dir> [--md]
The transcript dir is the one the Workflow tool prints (…/subagents/workflows/wf_…). With --md it prints a Markdown block
to paste into docs/workflows/runs.md. Times are local; a wait loop (until/sleep) counts under "wait:<what it waited on>".
Labels are the runner's: research:<part>, verify:<part>, fix:<part>, merge-check; a -retry suffix is a safety-stop retry.
"""
import datetime
import glob
import json
import os
import sys
from collections import defaultdict


def activity(name, cmd):
    if name in ("WebFetch", "WebSearch"):
        return "web: " + name
    if name != "Bash":
        return name if name in ("Read", "Edit", "Write", "Grep", "Glob") else "other tools"
    wait = "wait:" if ("until " in cmd or "sleep " in cmd) else ""
    for key, label in (("merge.py", "merge check"), ("merge_sim", "merge check"), ("stats.py", "merge check"),
                       ("curl ", "web: curl"), ("pdftotext", "web: pdf"), ("json.load", "json inspect")):
        if key in cmd:
            return wait + label
    if cmd.lstrip().startswith("git ") or "&& git " in cmd[:80]:
        return "git"
    return wait + "other bash"


def stamp(value):
    return datetime.datetime.fromisoformat(value.replace("Z", "+00:00"))


def main():
    folder = sys.argv[1]
    md = "--md" in sys.argv
    labels = [json.loads(line).get("label") for line in open(os.path.join(folder, "journal.jsonl"))
              if json.loads(line).get("type") == "started"]
    agents, tools = [], defaultdict(float)
    for path in glob.glob(os.path.join(folder, "agent-*.jsonl")):
        events, first, last = [], None, None
        for line in open(path):
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            if not entry.get("timestamp"):
                continue
            moment = stamp(entry["timestamp"])
            first, last = first or moment, moment
            message = entry.get("message")
            if isinstance(message, dict) and isinstance(message.get("content"), list):
                for part in message["content"]:
                    if part.get("type") == "tool_use":
                        events.append((moment, part["name"], part["input"].get("command") or ""))
        for k, (moment, name, cmd) in enumerate(events):
            end = events[k + 1][0] if k + 1 < len(events) else last
            tools[activity(name, cmd)] += (end - moment).total_seconds()
        if first:
            agents.append((first, last))
    agents.sort()
    rows = [(a, b, labels[k] if k < len(labels) else "?") for k, (a, b) in enumerate(agents)]
    span = (rows[-1][1] - rows[0][0]).total_seconds() / 60 if rows else 0
    by_role = defaultdict(float)
    for a, b, label in rows:
        by_role[label.split(":")[0]] += (b - a).total_seconds() / 60
    total = sum(tools.values()) or 1
    out = []
    out.append(f"{'| Agent | Start–end | Min |' if md else ''}")
    if md:
        out.append("|---|---|---|")
    for a, b, label in rows:
        span_text = f"{a.astimezone():%H:%M}–{b.astimezone():%H:%M}"
        minutes = (b - a).total_seconds() / 60
        out.append(f"| {label} | {span_text} | {minutes:.0f} |" if md else f"{span_text} {minutes:5.0f}m  {label}")
    out.append("")
    out.append(f"Wall clock {span:.0f} min; by role: " + ", ".join(f"{k} {v:.0f}" for k, v in sorted(by_role.items(), key=lambda x: -x[1])))
    out.append("")
    if md:
        out.append("| Activity | Min | Share |")
        out.append("|---|---|---|")
    for key, seconds in sorted(tools.items(), key=lambda x: -x[1]):
        out.append(f"| {key} | {seconds / 60:.0f} | {100 * seconds / total:.0f} % |" if md
                   else f"{seconds / 60:6.0f} min {100 * seconds / total:4.0f} %  {key}")
    print("\n".join(line for line in out if line is not None))


if __name__ == "__main__":
    main()
