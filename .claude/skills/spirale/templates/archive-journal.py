#!/usr/bin/env python3
"""Moves the older entries of journal.md to the month files journal/YYYY-MM.md, unchanged.

The journal is append-only and no entry is ever rewritten: moving an entry to the file of its month keeps its
text byte for byte. journal.md keeps its heading and the last entries, the only ones an iteration reads; the
month files are looked up by ID or by date (grep, or check.py --context ID), never read whole. The check
script counts iterations, events and archived changes on all the files, in order.

Standard library only (Python 3.10+). Run it from the project root, at a coherence review or when the check
script warns that journal.md has grown:

    python3 ~/.claude/skills/spirale/templates/archive-journal.py [--root DIR] [--spirale DIR] [--keep N] [--dry-run]

An entry starts at every line that begins with "## " outside an HTML comment, as the check script reads it
(inside a code fence too: do not write such a line in an entry). It replaces no file if the entries would not
stay in order (a month file that ends after the first entry to move), if no entry to move has a date or if the
text to write differs from the text read. The new files are written beside the old ones and then put in
place, the month files first and journal.md last: an interruption can leave an entry in both, never in
neither, and the next run does not append again an entry the month file already has. Then run the check script.
"""
import argparse
import os
import re
import sys
from pathlib import Path

HEADER = ("# Journal of the spiral: {month}\n\nEntries moved from `journal.md`, unchanged. Looked up by ID or by date "
          "(grep, or the check script with `--context ID`), never read whole.\n\n")
MONTH = re.compile(r"\d{4}-\d{2}\.md")


def load(path: Path) -> str:
    return path.read_bytes().decode("utf-8")  # from the bytes: the line endings stay as they are


def split(text: str) -> tuple[str, list[str]]:
    """Heading of the file and its entries, each from its "## " line to the next; comments are not entries."""
    comments = [m.span() for m in re.finditer(r"<!--.*?-->", text, flags=re.S)]
    starts = [m.start() for m in re.finditer(r"^## ", text, flags=re.M)
              if not any(a <= m.start() < b for a, b in comments)]
    if not starts:
        return text, []
    return text[:starts[0]], [text[a:b] for a, b in zip(starts, starts[1:] + [len(text)])]


def date(entry: str) -> str:
    m = re.match(r"## (\d{4}-\d{2}-\d{2})", entry)
    return m.group(1) if m else ""


def archive(journal: Path, folder: Path, keep: int, dry_run: bool) -> int:
    if not journal.is_file():
        print(f"ERROR: {journal} not found")
        return 1
    text = load(journal)
    mark = "\ufeff" if text.startswith("\ufeff") else ""  # a byte order mark stays at the top of journal.md
    head, found = split(text[len(mark):])
    head = mark + head
    move, kept = found[:-keep], found[-keep:]
    if not move:
        print(f"nothing to move: journal.md has {len(found)} entries, {keep} stay")
        return 0
    if not any(date(e) for e in move):
        print("ERROR: no entry to move has a date in its heading: nothing written")
        return 1
    months: dict[str, list[str]] = {}
    month = next(date(e)[:7] for e in move if date(e))
    for e in move:
        month = date(e)[:7] or month  # an entry without a date follows the one before it
        months.setdefault(month, []).append(e)
    if list(months) != sorted(months):
        print("ERROR: the entries of journal.md are not in order of date: nothing written")
        return 1
    if folder.exists() and not folder.is_dir():
        print(f"ERROR: {folder} is not a folder: nothing written")
        return 1
    later = sorted(p.stem for p in folder.iterdir() if MONTH.fullmatch(p.name) and p.stem > max(months)) if folder.is_dir() else []
    if later:
        print(f"ERROR: journal/{later[0]}.md comes after the entries to move: nothing written")
        return 1
    if head + "".join(e for g in months.values() for e in g) + "".join(kept) != text:
        print("ERROR: the text to write differs from the text read: nothing written")
        return 1
    writes: dict[Path, str] = {}
    already = 0
    for month, group in months.items():
        path = folder / f"{month}.md"
        old = load(path) if path.is_file() else HEADER.format(month=month)
        there = split(old)[1]
        new = [e for e in group if e not in there]  # left there by a move that was interrupted: not appended again
        already += len(group) - len(new)
        last = max((date(e) for e in there), default="")
        first = next((date(e) for e in new if date(e)), "")
        if last and first and first < last:
            print(f"ERROR: {path.name} ends on {last}, the first entry to move is dated {first}: nothing written")
            return 1
        if new:
            writes[path] = old + ("" if old.endswith("\n") else "\n") + "".join(new)
        print(f"journal/{month}.md: {len(new)} entries, {sum(len(e.encode('utf-8')) for e in new) / 1000:.1f} KB")
    writes[journal] = head + "".join(kept)
    if already:
        print(f"{already} entries were already in the month files: not appended again")
    print(f"journal.md: from {len(text.encode('utf-8')) / 1000:.1f} to {len(writes[journal].encode('utf-8')) / 1000:.1f} KB, "
          f"{len(kept)} entries stay")
    if dry_run:
        print("dry run: nothing written")
        return 0
    folder.mkdir(exist_ok=True)
    ready: list[tuple[Path, Path]] = []
    try:
        for path, new in writes.items():  # every file beside its place first: a failure here replaces nothing
            temp = path.with_name(path.name + ".tmp")
            ready.append((temp, path))
            temp.write_bytes(new.encode("utf-8"))
        for temp, path in ready:  # the month files first, journal.md last
            os.replace(temp, path)
    finally:
        for temp, _ in ready:
            temp.unlink(missing_ok=True)
    print("done: now run the check script")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Moves the older journal entries to journal/YYYY-MM.md, unchanged.")
    ap.add_argument("--root", default=".", help="project root (default: the current directory)")
    ap.add_argument("--spirale", default="docs/spirale", help="folder of state and journal, relative to the root")
    ap.add_argument("--keep", type=int, default=5, metavar="N", help="entries that stay in journal.md (default 5, at least 1)")
    ap.add_argument("--dry-run", action="store_true", help="say what would move, write nothing")
    a = ap.parse_args()
    if a.keep < 1:
        ap.error("--keep: at least 1 entry stays in journal.md")
    spir = Path(a.root).resolve() / a.spirale
    try:
        return archive(spir / "journal.md", spir / "journal", a.keep, a.dry_run)
    except (OSError, UnicodeError) as e:
        print(f"ERROR: {type(e).__name__}: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
