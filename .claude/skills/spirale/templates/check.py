#!/usr/bin/env python3
"""Mechanical check of the spiral files: state, journal, specification, OUTCOME.md and change plan.

Read-only and standard library only (Python 3.10+). Run it from the project root:

    python3 ~/.claude/skills/spirale/templates/check.py [--root DIR] [--spec FILE]
        [--spirale DIR] [--prototypes DIR] [--prototypes-from N] [--journal-from YYYY-MM-DD] [--project FILE]
        [--cap-from YYYY-MM-DD] [--context [ID ...]]

The journal is journal.md plus the month files journal/YYYY-MM.md, where archive-journal.py moves the older
entries: iterations, events and archived changes are counted on all of them, in order.
--context prints what an iteration needs to start, instead of reading the files whole, and runs no check:
with no ID the counters, the milestones, the open entries by priority, the questions not decided, the changes
not archived and the last journal entries; with IDs (Q12 D7 U3 CS2 P-041) every line that cites them in state,
archive and specification and the journal entries that cite them, each with file:line.
Without IDs it starts with one "read: <files>" line, the parts of the skill to read now: after-lca.md if LCA is
confirmed (LCA 5 at "yes" in the milestones), reviews.md if the coherence review is due or a commitment review
waits for confirmation, two-modes.md and sessions.md if the profile of project.md (--project) declares them.
A profile row at "no" turns the feature off; any other value, or no "Profile" section, counts as yes.
Without IDs it ends with one "STOP: <reasons>" line and exit 3 when the files show a reason to stop the loop: LCA
criteria 1-4 met and LCA not confirmed; no entry open or in progress and no change left to build; three
iterations in a row without progress; a commitment review due while the "LCA proposal" or two reviews wait for
the user's confirmation. The harness turns exit 3 into its way of stopping (project.md, "Harness").

Errors (exit 1): a check that did not run (it raised, or a spiral file exists and cannot be read, or is missing
while the other ones exist): a check not run must not read as one passed; line "Iterations run: N" missing or
iteration counter different from the iteration entries of the journal; "event" entry without
"Touches:"; [to verify] without an open Q entry or an accepted risk nearby; cited D or Q that does not exist;
D in the decision log with no recognizable backing; success condition CS-n without a measure nor an entry
covering it or, with the change plan, without a change that measures it on the product, an accepted risk or a
tracked entry of an increment that carries it (before the increment's LCA its changes are not in the plan);
validation seed that the seed register already
lists for another run, with another generator too, unless its use declares it "validation (reused)";
OUTCOME.md without criterion points, without the result of a point, without a verdict or, with the
independent check, without "Verdict before the check" or without the "Scope" line; validation seed of an
OUTCOME.md also used to calibrate, absent from the seed register (seeds.md next to state.md or, if that file
does not exist, the "Seed register" section of project.md) or already used by an earlier run; OUTCOME.md that declares "Status: in progress" (criterion written, run not finished: results, verdict,
check and seed register are checked on closing) but already has the result of a point or a verdict, or with
its seed in the register with a use other than "validation (in progress)"; finished OUTCOME.md with its seed
still "validation (in progress)"; accepted risk without a date or cited without the
"Accepted risks" section; Q entry closed as an accepted risk but absent from that section; counter of archived
changes different from the journal, or coherence review overdue (more than five changes archived since the
last one); incoherent change plan (D neither covered nor deferred, D or Q that does not exist, dependency on a
change that does not come earlier, archived change that depends on one not archived, open Q entry assigned
only to archived changes, open entry, in any section of state.md, whose gate is an archived or unknown change, folder of a change present
but "to do" in the plan, unknown status).
Warnings: a change not yet archived with more than five open Q entries, state.md with more than 25 KB of
text that can be shortened (history, closed entries, decided questions, surrounding text: the rows of entries not
closed, of questions not decided and of changes not archived do not count; with its two largest sections) or with
closed entries and decided questions to archive, journal.md over 30 KB (the older entries go to journal/ with
archive-journal.py), journal entries of journal.md over 1,500 characters (dated from --cap-from on or, without
it, from --journal-from on),
journal entries that are neither iteration nor event, versioned files over 500 KB under the prototypes or the
changes (raw outputs: read from git, skipped outside a repository),
coherence review due at the fifth archived change or overdue by iteration count, open A entry without a gate,
change "in progress" without its folder or archived with tasks to complete, more than one pending commitment
review, open entries in state-archive.md.
Limits of the reading: a gate is the phrase "before change N" (also "N, M and K") in the row of an entry, so
prose that uses the same words for something else is read as a gate; the use of a seed is the first word of its
cell ("validation", "calibration"); a reuse declared "validation (reused)" is listed, not compared with its
OUTCOME.md; a U question counts as decided when its row has the word "decided".
The part that takes judgment (a change that uses what is born in a later one, the quality of the evidence)
stays with the coherence review.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

Q_STATUSES = ("unresolved", "in progress", "open", "closed", "blocked", "deferred")
Q_OPEN = ("open", "in progress", "blocked", "unresolved")
Q_TRACKED = Q_OPEN + ("deferred",)  # an entry deferred with the reason keeps track of the uncertainty
CHANGE_STATUSES = ("to do", "in progress", "archived", "deferred")
STATE_MAX = 25_000  # bytes of what can be shortened in state.md (the rows of open entries, open questions and plan do not count)
CLOSED_MAX = 30  # closed Q rows that may stay in state.md
DECIDED_MAX = 10  # decided U questions that may stay in state.md
REVIEW_CHANGES = 5  # changes archived since the last coherence review that make it due
ENTRIES_MAX = 5  # open Q entries a change not yet archived may gather before it is split
JOURNAL_MAX = 30_000  # bytes of journal.md before its older entries move to journal/YYYY-MM.md
ENTRY_MAX = 1_500  # characters of a journal entry: the detail stays in OUTCOME.md or in the archived design
HEAVY_MAX = 500_000  # bytes of a versioned file under the prototypes or the changes: over it, it is a raw output

errors: list[str] = []
warnings: list[str] = []
info: list[str] = []


def read(path: Path, what: str, needed: bool = False) -> str | None:
    """A file that exists and cannot be read is an error: the checks that read it did not run, and a check that
    did not run must not read as one passed. A missing file is an error only when needed (the other spiral files
    exist), a warning otherwise."""
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except FileNotFoundError:
        if needed:
            errors.append(f"{what}: {path} not found: the checks that read it did not run")
        else:
            warnings.append(f"{what}: {path} not found")
        return None
    except OSError as e:
        errors.append(f"{what}: {path} not readable ({e}): the checks that read it did not run")
        return None
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)  # the formats in the templates' comments do not count


def clean(cell: str) -> str:
    return re.sub(r"[*\x60]", "", cell).strip()


def cells(row: str) -> list[str]:
    return [c.strip() for c in row.strip().strip("|").split("|")]


def sections(text: str, level: str = "## ") -> dict[str, str]:
    """Heading (without the hashes) -> body, for the headings of the given level."""
    out, heading, body = {}, "", []
    for line in text.splitlines():
        if line.startswith(level):
            out[heading] = "\n".join(body)
            heading, body = line[len(level):].strip(), []
        else:
            body.append(line)
    out[heading] = "\n".join(body)
    return out


def section(text: str, start: str) -> str | None:
    for heading, body in sections(text).items():
        if heading.lower().startswith(start.lower()):
            return body
    return None


def table(body: str) -> tuple[list[str], list[list[str]]]:
    """First table of the text: header and rows (without the dashes row)."""
    rows = [r for r in body.splitlines() if r.lstrip().startswith("|")]
    if not rows:
        return [], []
    head = [clean(c).lower() for c in cells(rows[0])]
    body_rows = [cells(r) for r in rows[1:] if not re.fullmatch(r"[\s|:\-–]*", r)]
    return head, body_rows


def expand(text: str, letter: str) -> set[str]:
    """Cited identifiers, ranges included: "D53-D56", "D1–D4", "Q66-69"."""
    found = set()
    for a, b in re.findall(rf"\b{letter}(\d+)\s*[–-]\s*{letter}?(\d+)\b", text):
        if int(a) <= int(b) <= int(a) + 200:
            found |= {f"{letter}{n}" for n in range(int(a), int(b) + 1)}
    found |= set(re.findall(rf"\b{letter}\d+\b", text))
    return found


def num(ident: str) -> int:
    m = re.search(r"\d+", ident)
    return int(m.group()) if m else 0


def q_status(cs: list[str]) -> str | None:
    for c in cs[2:]:
        c = clean(c).lower()
        for s in Q_STATUSES:
            if c == s or re.match(rf"{s}\b[\s:(;,—-]", c):
                return s
    return None


def q_entries(text: str) -> dict[str, str]:
    out = {}
    for line in text.splitlines():
        m = re.match(r"\|\s*\**(Q\d+)\**\s*\|", line)
        if m:
            out[m.group(1)] = q_status(cells(line)) or "?"
    return out


def q_rows(text: str) -> list[tuple[str, list[str]]]:
    return [(m.group(1), cells(line)) for line in text.splitlines()
            if (m := re.match(r"\|\s*\**(Q\d+)\**\s*\|", line))]


def priority(cs: list[str]) -> str:
    """A, B or C: the first cell after the question that starts with the letter (the "Pri." column of each Q table)."""
    for c in cs[2:]:
        if re.match(r"[ABC]\b", clean(c).upper()):
            return clean(c).upper()[0]
    return ""


def change_refs(text: str) -> list[str]:
    """Numbers (also with a leading letter) and backticked names in a text: "17", "C8", "`prova-completa`", "12 and 13"."""
    return [m.group(1) or m.group(0) for m in re.finditer(r"[A-Za-z]?\d+|`([^\x60]+)`", text)]


# ---------------------------------------------------------------- checks


def entries(text: str) -> list[tuple[str, str]]:
    """Journal entries in order: heading (without the hashes) and whole text, heading included."""
    out: list[list[str]] = []
    for line in text.splitlines():
        if line.startswith("## "):
            out.append([line[3:].strip(), line])
        elif out:
            out[-1][1] += "\n" + line
    return [(h, t.rstrip()) for h, t in out]


def check_journal(state: str, journal: str, start: str = "", current: str | None = None, cap_start: str | None = None) -> None:
    """journal: the month files and journal.md, in order; current: journal.md alone, the part that is read;
    start: entries dated before it keep the format of their time; cap_start: the same for their length."""
    cap_start = start if cap_start is None else cap_start
    if current is not None:
        size = len(current.encode("utf-8"))
        if size > JOURNAL_MAX:
            warnings.append(f"journal.md: {size / 1000:.0f} KB, over {JOURNAL_MAX // 1000}: move the older entries to "
                            f"journal/YYYY-MM.md with archive-journal.py (they are moved unchanged and still counted)")
        long = [(h, len(t)) for h, t in entries(current)
                if len(t) > ENTRY_MAX and ((date := re.match(r"\d{4}-\d{2}-\d{2}", h)) is None or date.group() >= cap_start)]
        if long:
            warnings.append(f'journal.md: {len(long)} entries over {ENTRY_MAX} characters, e.g. "{long[-1][0][:60]}" '
                            f"({long[-1][1]}): an entry is a few lines that point to OUTCOME.md or to the archived design")
    m = re.search(r"Iterations run:\s*\**(\d+)", state)
    if not m:
        errors.append('state.md: line "Iterations run: N" not found: the iteration counter is not checked')
    headings = [t for t in journal.splitlines() if t.startswith("## ")]
    iterations, events, other = [], 0, []
    for t in headings:
        it = re.search(r"·\s*iteration\s+(\d+)\b", t)
        if it:
            iterations.append(int(it.group(1)))
        elif re.search(r"·\s*event\b", t):
            events += 1
        elif (date := re.match(r"## (\d{4}-\d{2}-\d{2})", t)) is None or date.group(1) >= start:
            other.append(t[3:].strip())  # entries before --journal-from keep the format of their time
    if m and int(m.group(1)) != len(iterations):
        errors.append(f"state.md counts {m.group(1)} iterations, the journal has {len(iterations)} entries")
    doubles = sorted({n for n in iterations if iterations.count(n) > 1})
    if doubles:
        warnings.append(f"journal: iterations with more than one entry: {', '.join(map(str, doubles))}")
    if iterations and sorted(set(iterations)) != list(range(1, max(iterations) + 1)):
        missing = sorted(set(range(1, max(iterations) + 1)) - set(iterations))
        if missing:
            warnings.append(f"journal: iterations without an entry: {', '.join(map(str, missing))}")
    if other:
        warnings.append(f'journal: {len(other)} entries neither "iteration N" nor "event" (old format?), '
                        f'e.g. "{other[0][:80]}"')
    for heading, text in entries(journal):  # one by one: two entries may have the same heading
        if re.search(r"·\s*event\b", heading) and not re.search(r"Touches\s*:", text.partition("\n")[2]):
            errors.append(f'journal: event without "Touches: …": "{heading[:80]}"')
    last = max((i for i, t in enumerate(headings) if "coherence review" in t.lower()), default=-1)
    # "event · change N `name` archived" (template since 1.2) or the earlier form "change N `name` archived";
    # N may have a leading letter ("change C8"); "not archived" does not count
    archived = sum(1 for t in headings[last + 1:]
                   if "archived" in t.lower() and not re.search(r"\bnot\s+archived", t, re.I)
                   and re.search(r"change\s+[A-Za-z]?\d+", t, re.I))
    counter = re.search(r"Changes archived since the last coherence review:\s*\**(\d+)", state)
    if counter and int(counter.group(1)) != archived:
        errors.append(f"state.md counts {counter.group(1)} changes archived since the last coherence review, "
                      f"the journal has {archived}")
    if archived > REVIEW_CHANGES:
        errors.append(f"coherence review overdue: {archived} changes archived since the last review "
                      f"(it was due at the fifth)")
    elif archived >= REVIEW_CHANGES:
        warnings.append(f"coherence review overdue: {archived} changes archived since the last review; "
                        f"the next action is the review, before proposing other changes")
    info.append(f"journal: {len(iterations)} iterations, {events} events")


ORDINALS = ("first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth")


def check_threshold(name: str, text: str) -> None:
    """A text copied from the templates of an earlier version keeps the threshold of that version after the skill is
    upgraded, and the agent follows what it reads there, not what this script applies."""
    due = ORDINALS[REVIEW_CHANGES - 1]
    said = {m.group(1).lower() for m in re.finditer(r"\bat\s+the\s+(\w+)\s+(?:change\s+archived|the\s+review)", text, re.I)}
    if old := [o for o in ORDINALS if o in said and o != due]:
        warnings.append(f"{name}: the coherence review is said to be due at the {', '.join(old)} archived change, for the "
                        f"skill it is the {due}: text of an earlier version, align it with the template")


def check_reviews(state: str, reviews_dir: Path) -> None:
    m = re.search(r"Iterations run:\s*\**(\d+)", state)
    p = re.search(r"Next coherence review:[^\n]*?iteration\s+(\d+)", state)
    if m and p and int(m.group(1)) > int(p.group(1)):
        warnings.append(f"coherence review overdue: due at iteration {p.group(1)}, "
                        f"{m.group(1)} run")
    if not reviews_dir.is_dir():
        return
    numbers = sorted(num(f.stem) for f in reviews_dir.glob("R*.md"))
    c = re.search(r"Last confirmed commitment review:\s*\**R?(\d+)", state)
    if numbers and c:
        pending = [n for n in numbers if n > int(c.group(1))]
        if len(pending) > 1:
            warnings.append(f"more than one pending commitment review: {', '.join(f'R{n:02d}' for n in pending)}")


def check_risks(state: str) -> set[str]:
    """Accepted risks; returns the entries (Q, U) they cite."""
    body = section(state, "Accepted risks")
    if body is None:
        _, rows = table(section(state, "Milestones") or "")
        if any(re.search(r"accepted risks?", r[-1], re.I) for r in rows):  # only the status column
            errors.append('state.md: the milestones cite an accepted risk but the "Accepted risks" section is missing')
        else:
            warnings.append('state.md: "Accepted risks" section missing (old template?)')
        return set()
    head, rows = table(body)
    col = next((i for i, h in enumerate(head) if "accepted" in h), len(head) - 1)
    cited = set()
    for r in rows:
        if not any(clean(c) for c in r):
            continue
        date = clean(r[col]) if col < len(r) else ""
        if not re.search(r"\d{4}-\d{2}-\d{2}", date):
            errors.append(f'accepted risk without the date of the user\'s answer: "{clean(r[0])[:80]}"')
        cited |= set(re.findall(r"\b[QU]\d+\b", " ".join(r)))
    info.append(f"accepted risks: {sum(1 for r in rows if any(clean(c) for c in r))}")
    return cited


def shortenable(state: str) -> str:
    """state.md without the rows that are never shortened to stay under the threshold: Q entries not closed,
    U questions not decided, plan rows of changes not archived. What is left is history, closed entries,
    decided questions and the surrounding text."""
    out, plan = [], False
    for line in state.splitlines():
        if line.startswith("## "):
            plan = line[3:].strip().lower().startswith("implementation")
        elif line.lstrip().startswith("|"):
            cs = cells(line)
            if re.match(r"\|\s*\**Q\d+\**\s*\|", line):
                if q_status(cs) != "closed":
                    continue
            elif re.match(r"\|\s*\**U\d+", line):
                if not re.search(r"\bdecided\b", line, re.I):
                    continue
            elif (plan and re.fullmatch(r"[A-Za-z]?\d+", clean(cs[0]))
                  and not any(clean(c).lower().startswith("archived") for c in cs[2:])):
                continue
        out.append(line)
    return "\n".join(out)


def check_backlog(state: str, archive: str | None) -> dict[str, str]:
    q = q_entries(state)
    short = shortenable(state)
    total, kb = len(state.encode("utf-8")) / 1000, len(short.encode("utf-8")) / 1000
    if kb > STATE_MAX / 1000:
        sizes = sorted(((len(b.encode("utf-8")), h) for h, b in sections(short).items() if h), reverse=True)[:2]
        largest = ", ".join(f'"{h}" {n / 1000:.0f} KB' for n, h in sizes)
        warnings.append(f"state.md: {kb:.0f} KB of text that can be shortened, over {STATE_MAX // 1000} (the file has "
                        f"{total:.0f} KB: the rows of entries not closed, of questions not decided and of changes not "
                        f"archived do not count; largest sections: {largest}): closed entries and "
                        f"decided questions go to state-archive.md, then what is history (rows of archived changes, "
                        f"milestones reached); the text of an open entry is not shortened")
    closed = sorted((k for k, s in q.items() if s == "closed"), key=num)
    if len(closed) > CLOSED_MAX:
        warnings.append(f"state.md: {len(closed)} closed entries still in the file (from {closed[0]} to "
                        f"{closed[-1]}): they go to state-archive.md")
    decided = sum(1 for line in state.splitlines()
                  if re.match(r"\|\s*\**U\d+", line) and re.search(r"\bdecided\b", line, re.I))
    if decided > DECIDED_MAX:
        warnings.append(f"state.md: {decided} decided U questions still in the file: they go to state-archive.md")
    if archive is not None:
        qa = q_entries(archive)
        doubles = sorted(set(qa) & set(q), key=num)
        if doubles:
            warnings.append(f"entries both in state.md and in state-archive.md: {', '.join(doubles)}")
        still_open = sorted((k for k, s in qa.items() if s in Q_OPEN), key=num)
        if still_open:
            warnings.append(f"state-archive.md contains entries not closed: {', '.join(still_open)}")
        q = {**qa, **q}
    unknown = sorted((k for k, s in q.items() if s == "?"), key=num)
    if unknown:
        warnings.append(f"entry status not recognized: {', '.join(unknown[:12])}")
    return q


def decision_log(spec: str) -> dict[str, str]:
    return {m.group(1): line for line in spec.splitlines()
            if (m := re.match(r"\|\s*\**(D\d+)\**\s*\|", line))}


BACKING = re.compile(
    r"P-\d+|\bP\d+\b|principle|\bU\d+|user|https?://|source|documented|verified|change|\x60[a-z0-9]+(-[a-z0-9]+)+\x60|"
    r"prototype|\[documented|\[verified", re.I)


START = re.compile(r"\s*([-*+]|\d+\.)\s|\s*#|\s*\|")  # start of a list item, heading or table


def check_spec(spec: str, q: dict[str, str], d: dict[str, str], risk_entries: set[str]) -> None:
    lines = spec.splitlines()
    for i, line in enumerate(lines):
        if "[to verify]" not in line or line.lstrip().startswith(">"):
            continue
        # nearby = the table row, or the list item or paragraph that contains it
        a = b = i
        if not line.lstrip().startswith("|"):
            while a > 0 and lines[a - 1].strip() and not START.match(lines[a]):
                a -= 1
            while b + 1 < len(lines) and lines[b + 1].strip() and not START.match(lines[b + 1]):
                b += 1
        nearby = "\n".join(lines[a:b + 1])
        cited = expand(nearby, "Q")
        if any(q.get(x) in Q_TRACKED for x in cited):
            continue
        if re.search(r"accepted risks?", nearby, re.I) or (risk_entries & (cited | expand(nearby, "U"))):
            continue
        where = f"specification, line {i + 1}"
        if cited:
            statuses = ", ".join(f"{x} {q.get(x, 'nonexistent')}" for x in sorted(cited, key=num))
            errors.append(f"{where}: [to verify] with entries that are not open ({statuses})")
        else:
            errors.append(f"{where}: [to verify] without a Q entry or an accepted risk nearby")
    for ident, line in d.items():
        why = " ".join(cells(line)[1:])
        if not BACKING.search(why):
            errors.append(f"{ident}: no recognizable backing (P-NNN, source, user decision, change)")


def check_citations(name: str, text: str, q: dict[str, str], d: dict[str, str]) -> None:
    if d:
        for x in sorted(expand(text, "D") - set(d), key=num):
            errors.append(f"{name}: cites {x}, which is not in the decision log")
    if q:
        for x in sorted(expand(text, "Q") - set(q), key=num):
            errors.append(f"{name}: cites {x}, which is neither in the backlog nor in state-archive.md")


def check_conditions(spec: str, state: str, q: dict[str, str]) -> None:
    """Numbered success conditions (CS-n): each has the measure in its row, or a tracked entry that covers it."""
    conditions = [(m.group(1), cells(line)) for line in spec.splitlines()
                  if (m := re.match(r"\|\s*\**(CS\d+)\**\s*\|", line))]
    rows = q_rows(state)
    questions = [line for line in state.splitlines() if re.match(r"\|\s*\**U\d+", line)]
    risks = section(state, "Accepted risks") or ""
    for ident, cs in conditions:
        measure = clean(" ".join(cs[3:])) if len(cs) > 3 else ""
        if measure and not measure.startswith("<"):
            continue
        covered = (any(ident in " ".join(c) and q.get(x) in Q_TRACKED for x, c in rows)
                   or any(ident in line for line in questions) or ident in risks)
        if not covered:
            errors.append(f"{ident}: success condition without a measure in the specification nor a tracked Q entry, "
                          f"U question or accepted risk covering it")
    if conditions:
        info.append(f"success conditions: {len(conditions)}")


def check_risk_entries(state: str, risks: set[str]) -> None:
    """A Q entry closed as an accepted risk is cited in the "Accepted risks" section."""
    for ident, cs in q_rows(state):
        if re.search(r"accepted risks?", " ".join(cs[2:]), re.I) and ident not in risks:
            errors.append(f"{ident}: closed as an accepted risk but not cited in \"Accepted risks\"")


SEEDS = re.compile(r"\bseeds?\s*=?\s*(\d+(?:\s*(?:,|and)\s*\d+)*)", re.I)


def seeds(text: str) -> set[str]:
    return {n for group in SEEDS.findall(text) for n in re.findall(r"\d+", group)}


def register_body(spir: Path, project_p: Path) -> tuple[str | None, str]:
    """Text of the seed register and the file it is in: seeds.md next to state.md or, without it, the section of
    project.md (a project that has not moved its register)."""
    project = project_p.read_text(encoding="utf-8", errors="replace") if project_p.is_file() else ""
    old = section(project, "Seed register")
    own = spir / "seeds.md"
    if not own.is_file():
        return old, project_p.name
    if old is not None:
        warnings.append(f'seed register: {own.name} is read and the "Seed register" section of {project_p.name} is not: '
                        f"move its rows to {own.name} and remove the section")
    # the format in the template's comment does not count
    return re.sub(r"<!--.*?-->", "", own.read_text(encoding="utf-8", errors="replace"), flags=re.S), own.name


def seed_register(body: str | None) -> list[tuple[str, str, set[int]]] | None:
    """Rows of the seed register: seed, use, numbers of the runs P-NNN."""
    if body is None:
        return None
    return [(s, use, {int(n) for n in re.findall(r"P-0*(\d+)", run)}) for seed, use, run in register_rows(body)
            for s in seed]


def register_rows(body: str) -> list[tuple[list[str], str, str]]:
    """Rows of the seed register: seeds of the cell, use, run; the columns are found by their heading."""
    head, rows = table(body)

    def col(name: str, fallback: int) -> int:
        return next((i for i, h in enumerate(head) if h.startswith(name)), fallback)

    c_seed, c_use, c_run = col("seed", 0), col("use", 1), col("run", 2)
    return [(re.findall(r"\d+", re.sub(r"\(.*?\)", "", clean(r[c_seed]))), clean(r[c_use]).lower(), clean(r[c_run]))
            for r in rows if len(r) > max(c_seed, c_use, c_run)]


def run_keys(run: str) -> set[str]:
    """What identifies the run of a register row: its P-NNN and change numbers, or else its text."""
    text = run.split("(")[0].strip() or run  # what the parentheses add (the generator, a note) is not the run
    keys = {f"P{int(n)}" for n in re.findall(r"P-0*(\d+)", text)}
    keys |= {f"C{int(n)}" for n in re.findall(r"\bchange\s+[A-Za-z]?(\d+)", text, re.I)}  # "change 8" is "C8"
    return keys or {text.strip().lower()}


def check_seed_register(body: str | None) -> None:
    """A validation seed is new in the whole register: the number is spent for every generator."""
    if body is None:
        return
    seen: dict[str, list[tuple[set[str], str, str]]] = {}
    declared: list[str] = []
    for seed, use, run in register_rows(body):
        keys = run_keys(run)
        for s in seed:
            # the same run may list its validation seed twice (a rerun); any other row spends the number
            earlier = [text for k, u, text in seen.get(s, []) if not (k == keys and u.startswith("validation"))]
            if use.startswith("validation") and earlier:
                if re.search(r"\bre-?used\b", use):
                    declared.append(s)
                else:
                    errors.append(f'seed register: seed {s} is validation for "{run[:60]}" but the register already has it '
                                  f'for "{earlier[0][:60]}": a validation seed is new for every run, with another '
                                  f'generator too; take a new one, or declare the use "validation (reused)", which '
                                  f"counts as calibration")
            seen.setdefault(s, []).append((keys, use, run))
    info.append(f"seed register: {len(seen)} seeds"
                + (f", reuses declared (they count as calibration): {', '.join(declared)}" if declared else ""))


def list_item(body: str, start: str) -> str:
    """Text of the list item that begins with the given label, up to the next item."""
    for item in re.split(r"\n(?=\s*[-*] )", body):
        if re.match(rf"\s*[-*]\s*\**{start}", item, re.I):
            return item.split("\n\n")[0].split("\n|")[0]
    return ""


def check_outcomes(proto_dir: Path, start: int, register: list[tuple[str, str, set[int]]] | None = None,
                   where: str = "project.md") -> None:
    if not proto_dir.is_dir():
        warnings.append(f"prototypes: {proto_dir} not found")
        return
    outcomes = sorted(p for p in proto_dir.glob("*/OUTCOME.md") if num(p.parent.name[:4]) >= start)
    for p in outcomes:
        name = f"{p.parent.name}/OUTCOME.md"
        text = read(p, name)
        if text is None:
            continue
        crit = section(text, "Hypothesis and success criterion") or ""
        # "in progress" declared in the header: criterion written (and frozen), run not finished
        in_progress = bool(re.search(r"^\s*-\s*\*\*Status\*\*\s*:\s*in progress\b", text.split("\n## ", 1)[0], re.M | re.I))
        head, rows = table(crit)
        if not (head and head[0].startswith("point")):
            errors.append(f'{name}: the criterion table "Point | Threshold | Result" is missing')
        else:
            col = next((i for i, h in enumerate(head) if h.startswith("result")), len(head) - 1)
            for r in rows:
                e = clean(r[col]).lower() if col < len(r) else ""
                if in_progress and e:
                    errors.append(f'{name}: "Status: in progress" but point {clean(r[0])} already has a result: close the status')
                elif not in_progress and not re.match(r"(yes|no)\b", e):
                    errors.append(f"{name}: point {clean(r[0])} without a yes or no result")
        verdict = section(text, "Verdict")
        own = "\n".join(l for l in (verdict or "").splitlines()  # the other lines of the section name the verdicts
                        if not re.match(r"\W*(Verdict before|Criterion reinterpreted|Failed points)", l))
        has_verdict = verdict is not None and re.search(r"confirmed|refuted|partial|inconclusive", own, re.I)
        if in_progress:
            warnings.append(f"{name}: in progress, checks on results, verdict, independent check and seed register "
                            f"postponed to its closing")
            if has_verdict:
                errors.append(f'{name}: "Status: in progress" but with a verdict: close the status')
        elif not has_verdict:
            errors.append(f"{name}: verdict missing or not one of confirmed, refuted, partial, inconclusive")
        chk = section(text, "Independent check")
        if not in_progress and chk is not None and chk.strip() and not re.search(r"not required", chk.split("\n- ")[0], re.I):
            m = re.search(r"Verdict before the check\**\s*:\s*(.*)", verdict or "")
            if not m or clean(m.group(1)) in ("", "—", "-") or m.group(1).lstrip().startswith("<"):
                errors.append(f'{name}: independent check without "Verdict before the check"')
            m = re.search(r"Scope\**\s*:\s*(.*)", verdict or "")
            if not m or not clean(m.group(1)) or m.group(1).lstrip().startswith("<"):
                errors.append(f'{name}: independent check without the "Scope" line of the verdict (full or limited)')
        validation, calibration = seeds(list_item(crit, "Validation data")), seeds(list_item(crit, "Calibration data"))
        for s in sorted(validation & calibration, key=int):
            errors.append(f"{name}: seed {s} is both a calibration and a validation seed")
        if register is not None:
            n = num(p.parent.name[:4])
            for s in sorted(validation, key=int):
                earlier = sorted({x for seed, _, runs in register if seed == s for x in runs if x < n})
                uses = [use for seed, use, runs in register if seed == s and n in runs]
                if earlier:
                    errors.append(f"{name}: validation seed {s} was already used by P-{earlier[0]:03d}: for this "
                                  f"run it counts as calibration")
                elif in_progress:
                    if any(use != "validation (in progress)" for use in uses):
                        errors.append(f'{name}: "Status: in progress" but seed {s} is in the register as "{uses[0]}": '
                                      f'expected "validation (in progress)" or no row')
                elif any("in progress" in use for use in uses):
                    errors.append(f'{name}: run finished but seed {s} is still "validation (in progress)" in the seed '
                                  f'register: update the row to "validation"')
                elif not any(seed == s and "validation" in use and n in runs for seed, use, runs in register):
                    errors.append(f"{name}: validation seed {s} is not in the seed register of {where} "
                                  f"as validation of P-{n:03d}")
    info.append(f"OUTCOME.md checked: {len(outcomes)}")


def check_plan(state: str, q: dict[str, str], d: dict[str, str], changes_dir: Path | None = None,
               spec: str | None = None) -> None:
    body = section(state, "Implementation")
    head, rows = table(body or "")
    rows = [r for r in rows if any(clean(c) for c in r)]
    if not rows:
        info.append("change plan missing or empty (normal before LCA)")
        return

    def col(name: str, fallback: int) -> int:
        return next((i for i, h in enumerate(head) if h.startswith(name)), fallback)

    c_id, c_name, c_covers, c_dep, c_status = col("#", 0), col("change", 1), col("covers", 2), col("depends", 3), col("status", 4)
    plan = []
    for r in rows:
        if len(r) <= max(c_id, c_name, c_covers, c_dep, c_status):
            warnings.append(f"plan: unreadable row \"{'|'.join(r)[:80]}\"")
            continue
        name = re.match(r"\s*\x60?([^\x60:]+)", r[c_name])
        plan.append({"id": clean(r[c_id]), "name": name.group(1).strip() if name else "?",
                     "covers": r[c_covers], "dep": r[c_dep],
                     "status": clean(r[c_status]).split(":")[0].split("(")[0].strip().lower()})
    position = {num(c["id"]): i for i, c in enumerate(plan)}

    def dependencies(text: str) -> list[int]:
        text = re.sub(r"\(.*?\)", "", text).strip()
        out = []
        for part in re.split(r",\s*", text):
            m = re.fullmatch(r"[A-Za-z]*(\d+)\s*[–-]\s*[A-Za-z]*(\d+)", part.strip())
            out += list(range(int(m.group(1)), int(m.group(2)) + 1)) if m else [int(x) for x in re.findall(r"\d+", part)]
        return out

    covered, citations = set(), {}
    for i, c in enumerate(plan):
        who = f"change {c['id']} {c['name']}"
        if c["status"] not in CHANGE_STATUSES:
            errors.append(f"{who}: unknown status {c['status']!r}")
        d_cited = expand(c["covers"], "D")
        covered |= d_cited
        for x in sorted(d_cited - set(d), key=num):
            errors.append(f"{who}: {x} is not in the decision log")
        for x in sorted(expand(c["covers"], "Q"), key=num):
            citations.setdefault(x, []).append(i)
            if x not in q:
                errors.append(f"{who}: {x} is not in the backlog")
        for n in dependencies(c["dep"]):
            j = position.get(n)
            if j is None:
                errors.append(f"{who}: depends on change {n}, which does not exist")
            elif j >= i:
                errors.append(f"{who}: depends on change {plan[j]['id']}, which does not come earlier")
            elif c["status"] == "archived" and plan[j]["status"] != "archived":
                errors.append(f"{who}: archived, but change {plan[j]['id']} it depends on is {plan[j]['status']}")
    deferred = set()
    for line in state.splitlines():
        if re.search(r"deferred", line):
            deferred |= {x for x in expand(line, "D") if re.search(rf"\b{x}\b[^|\n]*deferred", line)}
    for x in sorted(set(d) - covered - deferred, key=num):
        errors.append(f"plan: {x} is neither covered by a change nor deferred")
    for x, idx in sorted(citations.items(), key=lambda v: num(v[0])):
        if q.get(x) == "open" and all(plan[i]["status"] == "archived" for i in idx):
            errors.append(f"plan: {x} is open but assigned only to archived changes "
                          f"({', '.join(plan[i]['id'] for i in idx)})")
    for c in plan:
        if c["status"] in ("to do", "in progress"):
            own = sorted((x for x in expand(c["covers"], "Q") if q.get(x) in Q_OPEN), key=num)
            if len(own) > ENTRIES_MAX:
                warnings.append(f"change {c['id']} {c['name']}: {len(own)} open Q entries ({', '.join(own)}), over "
                                f"{ENTRIES_MAX}: split it, or move fixes and leftovers to a consolidation change")
    # success conditions: each one sits in the change that measures it on the product, or is an accepted risk
    risks = section(state, "Accepted risks") or ""
    covers = " ".join(c["covers"] for c in plan)
    names, ids = {c["name"].lower() for c in plan}, {c["id"] for c in plan}
    # until an increment reaches its LCA its changes are not in the plan: its tracked entries carry its conditions
    increments = " ".join(" ".join(cs) for h, b in sections(state).items() if h.lower().startswith("increment")
                          for x, cs in q_rows(b) if q.get(x) in Q_TRACKED)
    for cs_id, cs in ((m.group(1), cells(line)) for line in (spec or "").splitlines()
                      if (m := re.match(r"\|\s*\**(CS\d+)\**\s*\|", line))):
        measure = " ".join(cs[3:]) if len(cs) > 3 else ""
        named = {x.lower() for x in re.findall(r"\x60([^\x60]+)\x60", measure)} & names
        numbered = ({num(x) for x in re.findall(r"\bchange\s+([A-Za-z]?\d+)\b", measure, re.I)}
                    & {num(x) for x in ids})
        if not (re.search(rf"\b{cs_id}\b", covers) or expand(measure, "Q") & expand(covers, "Q") or named
                or numbered or re.search(rf"\b{cs_id}\b", risks) or re.search(rf"\b{cs_id}\b", increments)):
            errors.append(f"{cs_id}: no change in the plan measures it on the product (its plan row does not cite it, "
                          f"its measure names neither a change nor a Q entry of the plan), it is not an accepted risk "
                          f"and no tracked entry of an increment carries it")
    without = sorted((x for x, s in q.items() if s in ("open", "blocked") and x not in citations), key=num)
    if without:
        info.append(f"open entries without a change: {', '.join(without)}")
    done = sum(c["status"] == "archived" for c in plan)
    info.append(f"plan: {len(plan)} changes, {done} archived; {len(d)} decisions, {len(covered & set(d))} covered")

    # gates: an entry says before which change it must close ("Before change N"), in "After LCA" or in an increment
    by_id = {c["id"]: c for c in plan}
    by_name = {c["name"].lower(): c for c in plan}
    by_num = {num(c["id"]): c for c in plan}  # "change 8" finds the plan row "C8"
    rows, heading = [], ""
    for line in state.splitlines():  # line by line: two sections may have the same heading
        if line.startswith("## "):
            heading = line[3:].strip()
        elif m := re.match(r"\|\s*\**(Q\d+)\**\s*\|", line):
            rows.append((heading, m.group(1), cells(line)))
    for heading, ident, cs in rows:  # the gates of every section: backlog, "After LCA", increments
        if q_status(cs) not in Q_OPEN:
            continue
        gates = []
        for m in re.finditer(r"\bbefore\b[^.;|\n]{0,40}?\bchanges?\s+"
                             r"((?:[A-Za-z]?\d+|`[^\x60]+`)(?:\s*(?:,|and)\s*(?:[A-Za-z]?\d+(?![\d-])|`[^\x60]+`))*)", " ".join(cs), re.I):
            for x in change_refs(m.group(1)):
                c = by_id.get(x) or by_name.get(x.lower()) or (by_num.get(num(x)) if x[-1].isdigit() else None)
                if c is None:
                    errors.append(f"{ident}: the gate names change \"{x}\", which is not in the plan")
                else:
                    gates.append(c)
        if gates and all(c["status"] == "archived" for c in gates):
            errors.append(f"{ident} is open but its gate (change {', '.join(c['id'] for c in gates)}) is archived")
        elif not gates and priority(cs) == "A" and heading.lower().startswith("after lca"):
            warnings.append(f"{ident}: open priority A entry without a gate (before which change it must close)")

    # change folders: "in progress" with its folder, no open task in the archive
    if changes_dir is not None and changes_dir.is_dir():
        open_dirs = {p.name for p in changes_dir.iterdir() if p.is_dir() and p.name != "archive"}
        archive_dir = changes_dir / "archive"
        archived_dirs = sorted(p for p in archive_dir.iterdir() if p.is_dir()) if archive_dir.is_dir() else []
        archived_names = {p.name.split("-", 3)[-1] for p in archived_dirs}
        for c in plan:
            who = f"change {c['id']} {c['name']}"
            if c["status"] == "to do" and c["name"] in open_dirs:
                errors.append(f"{who}: the change folder exists but the plan says \"to do\"")
            elif c["status"] == "in progress" and c["name"] not in open_dirs | archived_names:
                warnings.append(f"{who}: \"in progress\" in the plan, but the change folder is missing")
        for p in archived_dirs:
            tasks = p / "tasks.md"
            if not tasks.is_file():
                continue
            open_tasks = sum(1 for line in tasks.read_text(encoding="utf-8", errors="replace").splitlines()
                             if re.match(r"\s*[-*] \[ \]", line))
            if open_tasks:
                warnings.append(f"archived change {p.name}: {open_tasks} tasks without their completion mark")


def check_heavy(root: Path, folders: list[str]) -> None:
    """Versioned raw outputs: every clone and every search pays them, and nobody reads them whole."""
    try:
        r = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "--", *folders], capture_output=True, timeout=30, check=False)
    except (OSError, subprocess.TimeoutExpired):
        return
    if r.returncode:  # not a git repository: nothing is versioned
        return
    heavy = sorted(((p.stat().st_size, name) for name in r.stdout.decode("utf-8", errors="replace").split("\0")
                    if name and (p := root / name).is_file() and p.stat().st_size > HEAVY_MAX), reverse=True)
    if heavy:
        warnings.append(f"{len(heavy)} versioned files over {HEAVY_MAX // 1000} KB under {', '.join(folders)} "
                        f"({sum(s for s, _ in heavy) / 1e6:.1f} MB; the largest: {', '.join(n for _, n in heavy[:3])}): "
                        "a raw output goes in .gitignore, and the outcome keeps the command that makes it again, its "
                        "hash and the excerpt that decides each point (compressed, if making it again costs money)")


# ---------------------------------------------------------------- context


STOP_EXIT = 3  # exit code of --context when a reason to stop the loop holds


def lca_criteria(state: str) -> list[bool]:
    """The five LCA criteria of the milestones table: true where the status starts with "yes". LCA is confirmed
    when the fifth is."""
    _, rows = table(section(state, "Milestones") or "")
    status = {re.sub(r"\s+", " ", clean(r[0])): clean(r[-1]).lower() for r in rows if r and clean(r[0])}
    return [status.get(f"LCA {n}", "").startswith("yes") for n in range(1, 6)]


def review_due(state: str) -> bool:
    """The coherence review is due: the iterations run have reached the declared one, or the changes archived
    since the last review are five."""
    run = re.search(r"Iterations run:\s*\**(\d+)", state)
    due_at = re.search(r"Next coherence review:[^\n]*?iteration\s+(\d+)", state)
    archived = re.search(r"Changes archived since the last coherence review:\s*\**(\d+)", state)
    return (bool(run and due_at and int(run.group(1)) >= int(due_at.group(1)))
            or bool(archived and int(archived.group(1)) >= REVIEW_CHANGES))


def pending_reviews(state: str, reviews_dir: Path) -> list[Path]:
    """The commitment reviews written after the last confirmed one."""
    if not reviews_dir.is_dir():
        return []
    confirmed = re.search(r"Last confirmed commitment review:\s*\**R?(\d+)", state)
    last = int(confirmed.group(1)) if confirmed else 0
    return sorted(p for p in reviews_dir.glob("R*.md") if num(p.stem) > last)


def profile(project: str) -> dict[str, bool]:
    """The features of the profile of project.md that decide a part to read. A row at "no" turns it off; any
    other value (a placeholder <…>), a missing row or a missing section count as yes: existing projects do not migrate."""
    rows = {"two modes": r"two (modes|ways)", "sessions": r"sessions"}
    active = dict.fromkeys(rows, True)
    for r in table(section(project, "Profile") or "")[1]:
        for key, feature in rows.items():
            if len(r) > 1 and re.search(feature, clean(r[0]), re.I) and re.match(r"no\b", clean(r[1]), re.I):
                active[key] = False
    return active


def to_read(state: str, reviews_dir: Path | None, project: str) -> list[str]:
    """The parts of the skill to read at the start of this iteration (SKILL.md, table of the parts read on request)."""
    parts = []
    if lca_criteria(state)[4]:
        parts.append("after-lca.md")
    if review_due(state) or (reviews_dir is not None and pending_reviews(state, reviews_dir)):
        parts.append("reviews.md")
    active = profile(project)
    if active["two modes"]:
        parts.append("two-modes.md")
    if active["sessions"]:
        parts.append("sessions.md")
    return parts


def stop_reasons(state: str, reviews_dir: Path) -> list[str]:
    """The reasons to stop the loop that the files show (SKILL.md, "Stopping the loop"). A problem that needs the
    user (reference not configured, branch in conflict) stays with the agent: no file shows it."""
    reasons = []
    yes = lca_criteria(state)
    if all(yes[:4]) and not yes[4]:
        reasons.append("LCA criteria 1-4 met: write the commitment review \"LCA proposal\" and propose implementation")
    entries = [q_status(cells(line)) for line in state.splitlines() if re.match(r"\|\s*\**Q\d+\**\s*\|", line)]
    plan = section(state, "Implementation") or ""
    to_build = [r for r in table(plan)[1] if len(r) > 1 and re.fullmatch(r"[A-Za-z]?\d+", clean(r[0]))
                and not any(clean(c).lower().startswith(("archived", "deferred")) for c in r[2:])]
    if not any(s in ("open", "in progress") for s in entries) and not to_build:
        reasons.append("no backlog entry open or in progress, and no change left to build")
    m = re.search(r"without progress:\s*\**(\d+)", state)
    if m and int(m.group(1)) >= 3:
        reasons.append(f"{m.group(1)} iterations in a row without progress")
    if review_due(state):
        pending = pending_reviews(state, reviews_dir)
        proposal = [p.stem for p in pending if re.search(r"LCA proposal", p.read_text(encoding="utf-8", errors="replace"), re.I)]
        if len(pending) > 1 or proposal:
            which = ", ".join(proposal) if proposal else ", ".join(p.stem for p in pending)
            reasons.append(f"a commitment review is due and {which} waits for the user's confirmation")
    return reasons


def context(ids: list[str], files: list[tuple[str, str]], journals: list[tuple[str, str]],
            reviews_dir: Path | None = None, project: str = "") -> int:
    """What an iteration needs to start, with file:line, so that no file is read whole. files: state, archive,
    specification (name, raw text); journals: the month files and journal.md, in order; project: the text of
    project.md, for the profile. Without IDs it starts with the parts of the skill to read, if any, and ends with
    the reasons to stop the loop, if any, one "STOP:" line, and returns STOP_EXIT."""
    def short(line: str, n: int) -> str:
        line = line.strip()
        return line if len(line) <= n else line[:n] + " […]"

    def blank(text: str) -> str:  # the formats in the comments are not entries; the line numbers stay
        return re.sub(r"<!--.*?-->", lambda m: "\n" * m.group().count("\n"), text, flags=re.S)

    files = [(name, blank(text)) for name, text in files]
    journals = [(name, blank(text)) for name, text in journals]
    heads = [(name, i, line) for name, text in journals
             for i, line in enumerate(text.splitlines(), 1) if line.startswith("## ")]
    ids = [x for x in ids if x.strip()]
    if ids:
        for ident in ids:
            cite = re.compile(rf"(?<![\w-]){re.escape(ident)}(?![\w-]|\d)")
            letter = re.fullmatch(r"([A-Z]+)\d+", ident)  # a range cites it too: "Q2-Q4" cites Q3

            def cites(text: str) -> bool:
                return bool(cite.search(text)) or (letter is not None and ident in expand(text, letter.group(1)))

            print(f"== {ident}")
            for name, text in files:
                for i, line in enumerate(text.splitlines(), 1):
                    if cites(line):
                        own = re.match(rf"\|\s*\**{re.escape(ident)}\**\s*\|", line)  # its own row: whole
                        print(f"{name}:{i}: {short(line, 4000 if own else 240)}")
            for name, text in journals:
                lines = text.splitlines()
                starts = [i for i, line in enumerate(lines) if line.startswith("## ")]
                for a, b in zip(starts, starts[1:] + [len(lines)]):
                    if cites("\n".join(lines[a:b])):
                        print(f"{name}:{a + 1}: {short(lines[a], 160)}")
        return 0
    state_name, state = files[0]
    lines = state.splitlines()
    parts = to_read(state, reviews_dir, blank(project))
    if parts:
        print("read: " + ", ".join(parts))
    print(f"== {state_name}: counters")
    for line in lines:
        if line.startswith("## "):
            break
        if line.strip() and not line.startswith("# "):
            print(short(line, 240))
    print("== milestones")
    _, rows = table(section(state, "Milestones") or "")
    for r in rows:
        if r and clean(r[0]):
            print(f"{clean(r[0])}: {short(clean(r[-1]), 100)}")
    numbered = list(enumerate(lines, 1))
    opened = [(priority(cells(line)) or "?", num(m.group(1)), i, m.group(1), cells(line)) for i, line in numbered
              if (m := re.match(r"\|\s*\**(Q\d+)\**\s*\|", line)) and q_status(cells(line)) in Q_OPEN]
    print(f"== open entries: {len(opened)}")
    high = any(pri in ("A", "B") for pri, *_ in opened)  # with A or B entries open, the C ones are only named
    for pri, _, i, ident, cs in sorted(opened):
        if not (high and pri == "C"):
            print(f"{state_name}:{i}: {ident} {pri} {q_status(cs)} · {short(clean(cs[1]), 110)}")
    if high and any(pri == "C" for pri, *_ in opened):
        print("C: " + ", ".join(ident for pri, _, _, ident, _ in sorted(opened) if pri == "C"))
    print("== questions for the user not decided")
    for i, line in numbered:
        if (m := re.match(r"\|\s*\**(U\d+)", line)) and not re.search(r"\bdecided\b", line, re.I):
            print(f"{state_name}:{i}: {m.group(1)} · {short(clean((cells(line) + [''])[1]), 110)}")
    print("== changes not archived")
    plan = False
    for i, line in numbered:
        if line.startswith("## "):
            plan = line[3:].strip().lower().startswith("implementation")
        elif plan and line.lstrip().startswith("|"):
            cs = cells(line)
            if (len(cs) > 1 and re.fullmatch(r"[A-Za-z]?\d+", clean(cs[0]))
                    and not any(clean(c).lower().startswith("archived") for c in cs[2:])):
                print(f"{state_name}:{i}: {clean(cs[0])} {short(clean(cs[1]), 80)} · {short(clean(cs[-1]), 40)}")
    print("== last journal entries")
    for name, i, line in heads[-3:]:
        print(f"{name}:{i}: {short(line, 160)}")
    reasons = stop_reasons(state, reviews_dir) if state.strip() and reviews_dir is not None else []
    if reasons:
        print("STOP: " + "; ".join(reasons))
        return STOP_EXIT
    return 0


# ---------------------------------------------------------------- start


def main() -> int:
    ap = argparse.ArgumentParser(description="Mechanical check of the spiral files (read-only).")
    ap.add_argument("--root", default=".", help="project root (default: the current directory)")
    ap.add_argument("--spec", default="docs/architecture.md", help="specification, relative to the root")
    ap.add_argument("--spirale", default="docs/spirale", help="folder of state, journal and reviews")
    ap.add_argument("--prototypes", default="prototypes", help="prototypes folder")
    ap.add_argument("--prototypes-from", type=int, default=0, metavar="N",
                    help="check only the OUTCOME.md of prototypes from N on (those written with the new templates)")
    ap.add_argument("--journal-from", default="", metavar="YYYY-MM-DD",
                    help="do not report the format of journal entries dated before this day")
    ap.add_argument("--cap-from", default=None, metavar="YYYY-MM-DD",
                    help="do not report the length of journal entries dated before this day (default: --journal-from)")
    ap.add_argument("--project", default=None,
                    help="project.md, with the profile and with the seed register of a project that has no seeds.md "
                         "next to state.md (default: the first of next to state.md, the project's "
                         ".claude/skills/spirale/, next to templates/)")
    ap.add_argument("--openspec", default="openspec/changes", help="OpenSpec changes folder, relative to the root")
    ap.add_argument("--context", nargs="*", default=None, metavar="ID",
                    help="print what an iteration needs to start (counters, open entries, last journal entries) or, "
                         "with IDs (Q12 D7 U3 P-041), where they are cited, with file:line; no check is run")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    spir = root / a.spirale
    # the project's own files first: the skill folder may be the user's, shared by several projects
    places = [d / "project.md" for d in (spir, root / ".claude/skills/spirale", Path(__file__).resolve().parent.parent)]
    project_p = Path(a.project) if a.project else next((p for p in places if p.is_file()), places[-1])

    found = (spir / "state.md").exists() or (root / a.spec).exists()
    state = read(spir / "state.md", "state", found)
    spec = read(root / a.spec, "specification", found)
    months = (sorted(p for p in (spir / "journal").iterdir() if re.fullmatch(r"\d{4}-\d{2}\.md", p.name))
              if (spir / "journal").is_dir() else [])  # only the month files: any other file there is not journal
    if a.context is not None:
        def raw(p: Path) -> str:
            return p.read_text(encoding="utf-8", errors="replace") if p.is_file() else ""

        def name(p: Path) -> str:
            return str(p.relative_to(root)) if p.is_relative_to(root) else str(p)

        return context(a.context,
                       [(name(p), raw(p)) for p in (spir / "state.md", spir / "state-archive.md", root / a.spec)],
                       [(name(p), raw(p)) for p in (*months, spir / "journal.md")], spir / "reviews",
                       raw(project_p))
    current = read(spir / "journal.md", "journal", state is not None)
    older = [t for p in months if (t := read(p, "journal")) is not None]
    journal = "\n".join([*older, current]) if current is not None else None
    archive_p = spir / "state-archive.md"
    archive = read(archive_p, "archive") if archive_p.exists() else None

    def attempt(name: str, f, *args):
        try:
            return f(*args)
        except Exception as e:  # the other checks go on, but a check that did not run is not one passed
            errors.append(f'check "{name}" not run: {type(e).__name__}: {e}')
            return None

    if state is None and spec is None:
        errors.append(f"no spiral file in {root}: check --root and the paths")
    q, d, risks = {}, {}, set()
    if state is not None:
        q = attempt("backlog", check_backlog, state, archive) or {}
        risks = attempt("accepted risks", check_risks, state) or set()
        attempt("reviews", check_reviews, state, spir / "reviews")
        attempt("review threshold", check_threshold, "state.md", state.partition("\n## ")[0])
        if journal is not None:
            attempt("journal", check_journal, state, journal, a.journal_from, current, a.cap_from)
    if spec is not None:
        d = attempt("decision log", decision_log, spec) or {}
        if not d:
            warnings.append('specification: decision log (rows "| D<n> |") not found')
        attempt("specification", check_spec, spec, q, d, risks)
        attempt("citations in the specification", check_citations, "specification", spec, q, d)
    if state is not None:
        attempt("citations in state.md", check_citations, "state.md", state, q, d)
        attempt("change plan", check_plan, state, q, d, root / a.openspec, spec)
        attempt("accepted risks of the entries", check_risk_entries, state, risks)
    if spec is not None and state is not None:
        attempt("success conditions", check_conditions, spec, state, q)
    body, where = attempt("seed register", register_body, spir, project_p) or (None, "project.md")
    register = attempt("seed register", seed_register, body)
    attempt("seed register", check_seed_register, body)
    attempt("OUTCOME.md", check_outcomes, root / a.prototypes, a.prototypes_from, register, where)
    if (config := root / Path(a.openspec).parent / "config.yaml").is_file():
        attempt("review threshold", check_threshold, "config.yaml", config.read_text(encoding="utf-8"))
    attempt("heavy files", check_heavy, root, [a.prototypes, a.openspec])

    for x in info:
        print("info:", x)
    for x in warnings:
        print("WARNING:", x)
    for x in errors:
        print("ERROR:", x)
    print(f"{len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
