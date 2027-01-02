#!/usr/bin/env python3
"""Measures what the sessions of a project cost, from the transcripts the harness keeps.

The cost of the method is otherwise an estimate from file sizes. Claude Code keeps one JSONL transcript per
session and per subagent, and every answer of the model carries its token usage: this script adds them up by
day, tells the share spent in subagents and counts the delegations with the size of their briefs. It reads
numbers and sizes only, prints no text of the sessions and writes nothing.

Standard library only (Python 3.10+). Run it from the project root, at a commitment review:

    python3 ~/.claude/skills/spirale/templates/session-cost.py [--root DIR] [--transcripts DIR]
        [--from YYYY-MM-DD] [--to YYYY-MM-DD] [--opencode [DB] | --pi [DIR]]

Without --transcripts it looks in ~/.claude/projects/ for the folder of the project root (the path with every
character that is not a letter or a digit replaced by "-"). With --opencode it reads instead the database where
opencode keeps its sessions (default ~/.local/share/opencode/opencode.db, opened read-only): the sessions whose
folder is the root or below it, a child session counted as a subagent, the "task" and "subagent" tools as
delegations. With --pi it reads the sessions of pi (default the folder of the root in ~/.pi/agent/sessions/, or
under PI_CODING_AGENT_DIR), those in its subfolders counted as subagents. Days are those of the timestamps, in UTC. An
answer written more than once in a transcript (streaming, a resumed session) is counted once. "Read" is the
tokens of the context read back from the cache at every step, "written" those put in the cache, "output"
those the model wrote; the input outside the cache is added to "written". The subagent share is on the tokens
read. A step of a subagent is one request: the line of the steps says how long the delegations run and how much
of the subagents' tokens the long ones take. Exit 1 if no transcript is found: the measure is missing, not zero.
"""
import argparse
import json
import os
import re
import sqlite3
import statistics
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

DELEGATION_TOOLS = ("Agent", "Task")
OPENCODE_DELEGATION_TOOLS = ("task", "subagent")  # "task" up to opencode 1.x, "subagent" in the V2 runner
OPENCODE_DB = Path.home() / ".local" / "share" / "opencode" / "opencode.db"
LONG = 200  # steps beyond which a delegation counts as long (delegation.md asks for about 100)


def folder_of(root: Path) -> Path:
    return Path.home() / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(root))


def measure(files: list[Path], start: str, end: str) -> tuple[dict, dict, list[int], list[tuple[int, int]]]:
    """Usage by day, usage of the subagents, sizes of the briefs, steps and tokens read of each subagent."""
    days: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    sub: dict[str, int] = defaultdict(int)
    briefs: list[int] = []
    seen: set[tuple] = set()
    runs: list[tuple[int, int]] = []
    for f in files:
        side = "subagents" in f.parts
        steps = read = 0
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
                steps += 1
                read += got["read"]
                for block in msg.get("content") or []:
                    if isinstance(block, dict) and block.get("type") == "tool_use" and block.get("name") in DELEGATION_TOOLS:
                        briefs.append(len(str((block.get("input") or {}).get("prompt", ""))))
        if side and steps:
            runs.append((steps, read))
    return days, sub, briefs, runs


def measure_opencode(db: Path, root: Path, start: str, end: str) -> tuple[dict, dict, list[int], list[tuple[int, int]]]:
    """The same measures from the opencode database: one request per answer of the model that carries tokens."""
    days: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    sub: dict[str, int] = defaultdict(int)
    briefs: list[int] = []
    children: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    try:
        sessions = {sid: parent is not None for sid, parent, folder in
                    con.execute("SELECT id, parent_id, directory FROM session")
                    if folder == str(root) or str(folder).startswith(str(root) + "/")}

        def day_of(ms) -> str:
            return datetime.fromtimestamp((ms or 0) / 1000, timezone.utc).strftime("%Y-%m-%d")

        for sid, created, data in con.execute("SELECT session_id, time_created, data FROM message"):
            if sid not in sessions:
                continue
            try:
                msg = json.loads(data)
            except ValueError:
                continue
            tokens = msg.get("tokens") if isinstance(msg, dict) and msg.get("role") == "assistant" else None
            if not isinstance(tokens, dict):
                continue
            cache = tokens.get("cache") or {}
            got = dict(read=cache.get("read") or 0, written=(cache.get("write") or 0) + (tokens.get("input") or 0),
                       output=(tokens.get("output") or 0) + (tokens.get("reasoning") or 0), requests=1)
            day = day_of((msg.get("time") or {}).get("created") or created)
            if not any(got[k] for k in ("read", "written", "output")) or (start and day < start) or (end and day > end):
                continue
            for k, v in got.items():
                days[day][k] += v
                if sessions[sid]:
                    sub[k] += v
            if sessions[sid]:
                children[sid][0] += 1
                children[sid][1] += got["read"]
        for sid, created, data in con.execute("SELECT session_id, time_created, data FROM part"):
            if sid not in sessions or not (start <= day_of(created) and (not end or day_of(created) <= end)):
                continue
            try:
                part = json.loads(data)
            except ValueError:
                continue
            if isinstance(part, dict) and part.get("type") == "tool" and part.get("tool") in OPENCODE_DELEGATION_TOOLS:
                briefs.append(len(str(((part.get("state") or {}).get("input") or {}).get("prompt", ""))))
    finally:
        con.close()
    return days, sub, briefs, [(steps, read) for steps, read in children.values()]


def pi_folder_of(root: Path) -> Path:
    base = Path(os.environ.get("PI_CODING_AGENT_DIR") or Path.home() / ".pi" / "agent").expanduser()
    return base / "sessions" / f"--{re.sub(r'[/:]', '-', str(root).lstrip('/'))}--"


def measure_pi(folder: Path, start: str, end: str) -> tuple[dict, dict, list[int], list[tuple[int, int]]]:
    """The same measures from the sessions of pi; those of the subagents are in the subfolders (one per session that launches them, with pi-subagents; subagents/ before)."""
    days: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    sub: dict[str, int] = defaultdict(int)
    briefs: list[int] = []
    seen: set[str] = set()
    runs: list[tuple[int, int]] = []
    for f in sorted(folder.rglob("*.jsonl")):
        side = len(f.relative_to(folder).parts) > 1
        steps = read = 0
        with f.open(encoding="utf-8", errors="replace") as lines:
            for line in lines:
                if '"usage"' not in line:
                    continue
                try:
                    row = json.loads(line)
                except ValueError:
                    continue
                msg = row.get("message") if isinstance(row, dict) and row.get("type") == "message" else None
                use = msg.get("usage") if isinstance(msg, dict) and msg.get("role") == "assistant" else None
                day = str(row.get("timestamp", ""))[:10] if isinstance(row, dict) else ""
                if not isinstance(use, dict) or not day or (start and day < start) or (end and day > end):
                    continue
                key = msg.get("responseId") or f"{row.get('id')} {row.get('timestamp')}"  # a forked session repeats the entries of its parent
                if key in seen:
                    continue
                seen.add(key)
                got = dict(read=use.get("cacheRead") or 0, written=(use.get("cacheWrite") or 0) + (use.get("input") or 0),
                             output=use.get("output") or 0, requests=1)
                for k, v in got.items():
                    days[day][k] += v
                    if side:
                        sub[k] += v
                steps += 1
                read += got["read"]
                for block in msg.get("content") or []:
                    if isinstance(block, dict) and block.get("type") == "toolCall" and block.get("name") in ("subagent", "Agent"):
                        briefs.append(len(str((block.get("arguments") or {}).get("prompt", ""))))
        if side and steps:
            runs.append((steps, read))
    return days, sub, briefs, runs


def m(n: float) -> str:
    return f"{n / 1e6:.1f}M"


def main() -> int:
    ap = argparse.ArgumentParser(description="Token cost of the sessions of a project, from the transcripts (read-only).")
    ap.add_argument("--root", default=".", help="project root (default: the current directory)")
    ap.add_argument("--transcripts", default=None, help="folder of the transcripts (default: the one of the root in ~/.claude/projects)")
    ap.add_argument("--from", dest="start", default="", metavar="YYYY-MM-DD", help="first day to count")
    ap.add_argument("--to", dest="end", default="", metavar="YYYY-MM-DD", help="last day to count")
    ap.add_argument("--opencode", nargs="?", const=str(OPENCODE_DB), default=None, metavar="DB",
                    help=f"read the sessions of opencode from its database (default: {OPENCODE_DB})")
    ap.add_argument("--pi", nargs="?", const="", default=None, metavar="DIR",
                    help="read the sessions of pi (default: the folder of the root in ~/.pi/agent/sessions)")
    a = ap.parse_args()
    if a.pi is not None and a.opencode is not None:
        ap.error("--pi and --opencode exclude each other")
    root = Path(a.root).resolve()
    if a.opencode is not None:
        folder = Path(a.opencode)
        if not folder.is_file():
            print(f"ERROR: no opencode database in {folder}: the measure is missing")
            return 1
        try:
            days, sub, briefs, runs = measure_opencode(folder, root, a.start, a.end)
        except sqlite3.Error as e:
            print(f"ERROR: the opencode database {folder} cannot be read ({e}): the measure is missing")
            return 1
        where = f"opencode sessions: {folder}, folder {root}"
    elif a.pi is not None:
        folder = Path(a.pi) if a.pi else pi_folder_of(root)
        days, sub, briefs, runs = measure_pi(folder, a.start, a.end)
        where = f"pi sessions: {folder}"
    else:
        folder = Path(a.transcripts) if a.transcripts else folder_of(root)
        files = sorted(folder.rglob("*.jsonl")) if folder.is_dir() else []
        days, sub, briefs, runs = measure(files, a.start, a.end)
        where = f"transcripts: {folder} ({len(files)} files)"
    if not days:
        print(f"ERROR: no session with token usage in {folder}: the measure is missing")
        return 1
    total: dict[str, int] = defaultdict(int)
    print(where)
    print(f"{'day':<12}{'requests':>9}{'written':>10}{'read':>10}{'output':>9}")
    for day in sorted(days):
        d = days[day]
        for k, v in d.items():
            total[k] += v
        print(f"{day:<12}{d['requests']:>9}{m(d['written']):>10}{m(d['read']):>10}{m(d['output']):>9}")
    print(f"{'total':<12}{total['requests']:>9}{m(total['written']):>10}{m(total['read']):>10}{m(total['output']):>9}")
    print(f"context read per request: {total['read'] / total['requests'] / 1000:.0f} k tokens on average")
    share = 100 * sub["read"] / total["read"] if total["read"] else 0
    agents = len(runs)
    print(f"subagents: {agents} transcripts, {sub['requests']} requests, {share:.0f}% of the tokens read"
          + (f", {m(sub['read'] / agents)} read and {sub['requests'] / agents:.0f} requests each on average" if agents else ""))
    if runs:
        steps = sorted(s for s, _ in runs)
        long_read, all_read = sum(r for s, r in runs if s > LONG), sum(r for _, r in runs)
        print(f"subagent steps: {statistics.median(steps):.0f} at the median, one in ten over {steps[int(len(steps) * 0.9)]}, "
              f"the longest {steps[-1]}; {sum(s > LONG for s in steps)} over {LONG} steps, with "
              f"{100 * long_read / all_read if all_read else 0:.0f}% of the subagents' tokens read")
    if briefs:
        ordered = sorted(briefs)
        print(f"delegations: {len(briefs)}, brief of {statistics.median(ordered):.0f} characters at the median, "
              f"one in ten over {ordered[int(len(ordered) * 0.9)]}, the longest {ordered[-1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
