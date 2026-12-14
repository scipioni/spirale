#!/usr/bin/env python3
"""Measures what the sessions of a project cost, from the transcripts the harness keeps.

The cost of the method is otherwise an estimate from file sizes. Claude Code keeps one JSONL transcript per
session and per subagent, and every answer of the model carries its token usage: this script adds them up by
day, tells the share spent in subagents and counts the delegations with the size of their briefs. It reads
numbers and sizes only, prints no text of the sessions and writes nothing.

Standard library only (Python 3.10+). Run it from the project root, at a commitment review:

    python3 .claude/skills/spirale/templates/session-cost.py [--root DIR] [--transcripts DIR]
        [--from YYYY-MM-DD] [--to YYYY-MM-DD]

Without --transcripts it looks in ~/.claude/projects/ for the folder of the project root (the path with every
character that is not a letter or a digit replaced by "-"). Days are those of the timestamps, in UTC. An
answer written more than once in a transcript (streaming, a resumed session) is counted once. "Read" is the
tokens of the context read back from the cache at every step, "written" those put in the cache, "output"
those the model wrote; the input outside the cache is added to "written". The subagent share is on the tokens
read. Exit 1 if no transcript is found: the measure is missing, not zero.
"""
import argparse
import json
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

DELEGATION_TOOLS = ("Agent", "Task")


def folder_of(root: Path) -> Path:
    return Path.home() / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(root))


def measure(files: list[Path], start: str, end: str) -> tuple[dict, dict, list[int], int]:
    """Usage by day, usage of the subagents, sizes of the briefs and number of subagent transcripts."""
    days: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    sub: dict[str, int] = defaultdict(int)
    briefs: list[int] = []
    seen: set[tuple] = set()
    agents = 0
    for f in files:
        side = "subagents" in f.parts
        counted = False
        with f.open(encoding="utf-8", errors="replace") as lines:
            for line in lines:
                if '"usage"' not in line:
                    continue
                try:
                    row = json.loads(line)
                except ValueError:
                    continue
                msg = row.get("message") if isinstance(row, dict) else None
                use = msg.get("usage") if isinstance(msg, dict) else None
                day = str(row.get("timestamp", ""))[:10] if isinstance(row, dict) else ""
                if not isinstance(use, dict) or not day or (start and day < start) or (end and day > end):
                    continue
                key = (msg.get("id"), row.get("requestId"))
                if key != (None, None):
                    if key in seen:
                        continue
                    seen.add(key)
                got = dict(read=use.get("cache_read_input_tokens") or 0,
                           written=(use.get("cache_creation_input_tokens") or 0) + (use.get("input_tokens") or 0),
                           output=use.get("output_tokens") or 0, requests=1)
                for k, v in got.items():
                    days[day][k] += v
                    if side or row.get("isSidechain"):
                        sub[k] += v
                counted = True
                for block in msg.get("content") or []:
                    if isinstance(block, dict) and block.get("type") == "tool_use" and block.get("name") in DELEGATION_TOOLS:
                        briefs.append(len(str((block.get("input") or {}).get("prompt", ""))))
        agents += side and counted
    return days, sub, briefs, agents


def m(n: float) -> str:
    return f"{n / 1e6:.1f}M"


def main() -> int:
    ap = argparse.ArgumentParser(description="Token cost of the sessions of a project, from the transcripts (read-only).")
    ap.add_argument("--root", default=".", help="project root (default: the current directory)")
    ap.add_argument("--transcripts", default=None, help="folder of the transcripts (default: the one of the root in ~/.claude/projects)")
    ap.add_argument("--from", dest="start", default="", metavar="YYYY-MM-DD", help="first day to count")
    ap.add_argument("--to", dest="end", default="", metavar="YYYY-MM-DD", help="last day to count")
    a = ap.parse_args()
    folder = Path(a.transcripts) if a.transcripts else folder_of(Path(a.root).resolve())
    files = sorted(folder.rglob("*.jsonl")) if folder.is_dir() else []
    days, sub, briefs, agents = measure(files, a.start, a.end)
    if not days:
        print(f"ERROR: no transcript with token usage in {folder}: the measure is missing")
        return 1
    total: dict[str, int] = defaultdict(int)
    print(f"transcripts: {folder} ({len(files)} files)")
    print(f"{'day':<12}{'requests':>9}{'written':>10}{'read':>10}{'output':>9}")
    for day in sorted(days):
        d = days[day]
        for k, v in d.items():
            total[k] += v
        print(f"{day:<12}{d['requests']:>9}{m(d['written']):>10}{m(d['read']):>10}{m(d['output']):>9}")
    print(f"{'total':<12}{total['requests']:>9}{m(total['written']):>10}{m(total['read']):>10}{m(total['output']):>9}")
    print(f"context read per request: {total['read'] / total['requests'] / 1000:.0f} k tokens on average")
    share = 100 * sub["read"] / total["read"] if total["read"] else 0
    print(f"subagents: {agents} transcripts, {sub['requests']} requests, {share:.0f}% of the tokens read"
          + (f", {m(sub['read'] / agents)} read and {sub['requests'] / agents:.0f} requests each on average" if agents else ""))
    if briefs:
        ordered = sorted(briefs)
        print(f"delegations: {len(briefs)}, brief of {statistics.median(ordered):.0f} characters at the median, "
              f"one in ten over {ordered[int(len(ordered) * 0.9)]}, the longest {ordered[-1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
