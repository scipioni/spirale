# Spirale: evidence-driven design

A method for building a project's specification with an agent, verifying every choice before writing the code.

[![Spirale: the method on one page](docs/spirale.svg)](docs/spirale.pdf)

*The method on one page: [A4 PDF](docs/spirale.pdf) · [SVG](docs/spirale.svg) · with more detail: [A3 PDF](docs/spirale-a3.pdf) · [Italiano](it/README.md)*

The operating procedure is a skill for Claude Code, opencode and pi, in `.claude/skills/spirale/`. This page says what the method is and how to start; the rules are in the skill.

## In short

```mermaid
flowchart LR
  subgraph P["Person"]
    direction TB
    P1["Scope, principles,<br/>success conditions"]
    P2["Answers the U questions,<br/>confirms commitment reviews,<br/>authorizes spending"]
  end
  subgraph S["Spirale · one turn = one iteration = one commit"]
    direction LR
    A["1 · Choose<br/>the riskiest open question<br/>RE = Prob. × Imp."] --> B["2 · Criterion<br/>hypothesis and threshold,<br/>fixed before running"]
    B --> C["3 · Evidence<br/>inventory · research ·<br/>prototype · differential"]
    C --> D["4 · Verdict<br/>independent check<br/>when it matters"]
    D --> E["5 · Specification<br/>to verify → verified,<br/>decisions D, new questions"]
    E -- "next turn" --> A
  end
  P1 -- "LCO" --> A
  E -- "every 5 turns, after LCA<br/>at the fifth archived change:<br/>commitment review" --> P2
  P2 -- "course confirmed<br/>or corrected" --> A
  E -- "LCA: no open A question,<br/>every decision backed,<br/>end-to-end run" --> Z(["Specification ready<br/>for implementation"])
  Z -- "change plan" --> O(["OpenSpec:<br/>change → code → IOC"])
```

An agent works in a loop, one question at a time. On each turn it picks the riskiest question still open, settles it with evidence (a small prototype, a primary source, the study of a reference system) and updates the specification. The person decides scope, principles, requirements and spending; the agent decides the technical choices. The loop ends at a declared milestone, when the specification is ready for implementation.

The product is **the specification**, not the code: prototypes are throwaway and exist only to decide.

| Use it for | Do not use it for |
| --- | --- |
| a new project with many technical uncertainties | small changes to code in production and covered by tests |
| the rebuild of an existing system (the "reference") | product or market questions, which no prototype answers |
| a technology choice to justify with measurements and sources | a specification already decided: start straight from OpenSpec |

## Principles

1. **Evidence before opinions.** Every technical statement says where it comes from: a prototype, a source, or that it is still to be verified.
2. **Risk decides the order and the amount of work.** A small risk does not deserve a prototype.
3. **Criterion fixed before measuring.** Question, hypothesis and threshold are not changed after seeing the results.
4. **One question per iteration, one commit per iteration.** The loop can be interrupted and resumed at any time.
5. **Minimal, throwaway prototypes.** Each proves one thing, with synthetic data and pinned versions.
6. **Simplifying is worth as much as adding.** Periodic reviews remove what the evidence made unnecessary.
7. **Technical autonomy, human decisions.** Scope, principles, requirements, spending and credentials stay with the person.
8. **A negative result is a result.** "Refuted" and "inconclusive" change the specification as much as "confirmed".
9. **There is a finish line.** The loop declares when the specification is ready and stops.
10. **Confidentiality.** No real data in the repository; on real systems only reads, metadata and counts.

## One iteration

Each invocation of `/spirale` runs one iteration and leaves the repository consistent.

1. **Choice.** The open backlog entry with the highest risk; among equals, the cheapest to test.
2. **Criterion.** Question, hypothesis and numbered points with their thresholds, written in `prototypes/NNN-slug/OUTCOME.md` before running.
3. **Work.** One of four types, or a combination: inventory of the reference, research on primary sources, prototype, differential comparison with the reference.
4. **Verdict.** Every point gets a yes or a no: "confirmed", "partial", "refuted" or "inconclusive".
5. **Specification.** Markers, decisions D and new questions updated; state, journal, a single commit. An iteration that does not change the specification produced nothing.

**Risk.** Every entry carries `RE = Prob. × Imp.`, each from 1 to 3: the probability that the hypothesis is false, and the impact on the specification if it is (a line, a section, the architecture).

| Priority | When | Work |
| --- | --- | --- |
| A | blocks other entries or a milestone, or `RE ≥ 6` | prototype or differential |
| B | `RE` 3 or 4 | research, a prototype if sources are not enough |
| C | `RE ≤ 2` | research or a note |

**What makes the evidence count.**

- An ambiguous point counts in its strictest reading; a criterion reinterpreted after the data caps the verdict at "partial".
- Calibration and validation are kept apart, for data, cases and examiner. A validation seed whose measure has been read is spent.
- The bench runs on the product's path and triggers its guarantees; what it does not trigger is a scope limit of the verdict.
- When the run matters, a fresh subagent reviews the criterion before the run (what would make it pass wrongly) and another rereads criterion, code and output after it, without knowing the verdict.
- A non-deterministic measure is credited only beyond the spread measured with the code unchanged.
- Long, well-bounded work goes to subagents on cheaper models, with a step limit; judgement and reviews do not.

The rules are in `bench.md`, `reviews.md` and `delegation.md`.

**Markers in the specification.** Whoever opens it sees what is proven and what is still a hypothesis.

| Marker | Meaning |
| --- | --- |
| `[to verify]` | hypothesis not yet proven: it has a backlog entry |
| `[verified: P-NNN]` | proven by a prototype, with measurements in its `OUTCOME.md` |
| `[documented: source]` | verified on sources only |
| `[provisional: awaiting decision]` | temporary choice on a question that belongs to the person |

## Milestones

The loop generates questions faster than it closes them: without a finish line it never ends.

- **LCO, objectives.** Scope, principles, out of scope and numbered **success conditions** (`CS1`, `CS2`…), each with its measure, confirmed by the person.
- **LCA, architecture.** The specification is ready for implementation when:
    1. no question of priority A is open;
    2. no architectural `[to verify]` lacks an entry or an accepted risk;
    3. every decision D is backed by a prototype, a source or a decision of the person;
    4. an end-to-end run with the production model, on the bench declared in `project.md`, is "confirmed", with a check on data not used for calibration;
    5. the latest commitment review is confirmed.
- **IOC, operational capability.** Every change in the plan archived or deferred; no open A entry; the end-to-end run repeated on the product with the same bench and threshold; every success condition measured on the product; if there is an interface, a usage test by a real person.

An **accepted risk** can stand in for a criterion only when the person has answered, and is written in `state.md`.

**Commitment review.** Every five iterations, and after LCA at the fifth archived change, the agent rereads the whole specification, simplifies it and writes one page for the person: what changed, the five main risks, the pending questions, the proposal for the next turn. The loop never drifts more than two reviews away from what the person has seen, and silence confirms nothing.

A feature that contradicts a principle or a proven decision after LCA becomes an **increment**, with its own LCO, LCA and IOC.

## From LCA to code: OpenSpec

At LCA the spiral has decided the architecture, not the detailed behavior. Implementation proceeds by changes with [OpenSpec](https://github.com/Fission-AI/OpenSpec). The two tools hand work to each other; they do not overlap.

| | Spirale | OpenSpec |
| --- | --- | --- |
| Question | which architecture holds? | what must this change do? |
| Unit | question Q → evidence → decision D | change → specs → code |
| Proof | throwaway prototype, `OUTCOME.md` | scenarios checked by the product's tests |
| Writes | specification, `state.md`, journal, `prototypes/` | `openspec/`, product code |
| Does not touch | `openspec/` and the product code | scope, principles and decisions D |

- **Change plan.** In `state.md`: the ordered list of changes, each with the D and Q it covers. Every D and every success condition sits in a change or is deferred; the check script gives an error on the uncovered ones.
- **A change.** The proposal cites the D, P and Q it implements and does not reopen them. A change that touches a guarantee, a number or data writes its acceptance criterion in the design before the code, and the new tests must first fail on the code as it was. The product is written from the specs, not copied from `prototypes/`.
- **Back to the spiral.** A technical uncertainty that changes what gets built becomes a Q entry and one iteration, not a choice made at the desk in the design. A principle or a D that does not hold reopens LCA or opens an increment. A product choice becomes a U question.
- **The run of a milestone** has a change of its own, with the product frozen; fixes go in a change before it.
- **Two modes.** The heavy mode protects guarantees, numbers, data and security. For the interface and an agent's behavior a project can declare a light mode: direct changes, a short loop with the person, an exit criterion for every improvement cycle.

The rules are in `after-lca.md` and `two-modes.md`; `templates/openspec-config.yaml` carries them into every OpenSpec artifact.

## Who decides

The agent asks no questions during an iteration: it records product choices as U questions, with a recommendation, and carries on with a provisional choice.

| The agent decides | The person decides |
| --- | --- |
| libraries, versions, formats, protocols, configuration | scope, principles, out of scope, success conditions |
| structure of components and files | requirements of the reference to keep or drop |
| risk and order of entries, verdicts | spending, credentials, accepted risks, merge and push |

The loop stops at LCA, when nothing is open, when a commitment review waits and cannot be replaced, after three iterations without progress, or when the person is needed.

The method works best with two sessions: one runs the loop and owns the repository, the other directs with the person and looks at the specification from outside (`sessions.md`).

## The files

All the state lives in versioned files: nothing stays in the agent's head or in a chat. These are the default paths; each project declares its own in `project.md`.

| File | Content |
| --- | --- |
| `docs/architecture.md` | the specification: scope, principles, architecture, decisions D, open questions |
| `docs/spirale/state.md` | milestones, backlog (Q), questions for the person (U), accepted risks, change plan |
| `docs/spirale/journal.md` | one entry per iteration or event, append-only; older entries in `journal/YYYY-MM.md` |
| `docs/spirale/reviews/R<NN>.md` | commitment reviews |
| `docs/spirale/reference.md`, `parity.md` | where the reference is and what is allowed; its functional inventory and how it is covered |
| `docs/spirale/seeds.md`, `prototypes/bench.csv` | the seed register and the shared bench, if any |
| `prototypes/NNN-slug/` | prototype code, `OUTCOME.md`, a single command to rerun |
| `openspec/` | after LCA: changes and archived behavior specs |
| `.claude/skills/spirale/` | `SKILL.md` and its parts, `project.md`, `criteria.md`, `templates/` |
| `HANDOFF.md` | handoff note between sessions |

The **check script** (`templates/check.py`, standard library only) checks the mechanical part before every commit: counters and journal, every `[to verify]` with its entry, D and Q cited and covered, complete outcomes, seeds, file sizes, the change plan. With `--context` it prints what an iteration needs to start, or every line that cites an ID, and exits with 3 when the loop must stop. Its tests are in `tests/test_check.py`.

## Getting started

Almost all the human work is at the beginning.

1. Write the initial specification: scope, principles, rough architecture, out of scope, every technical hypothesis marked `[to verify]`. Write **all** the principles that matter and the success conditions: the loop optimizes only what it finds written.
2. Copy the skill and fill in `project.md` (profile, paths, confidentiality, models, end-to-end run, autonomy after LCA) and, if there is a system to replicate, `reference.md`.
3. Launch a single iteration and watch one or two, then start the loop.
4. Confirm the commitment reviews and answer the U questions; at LCA, review the specification and merge.
5. After LCA: `openspec init`, fill in `openspec/config.yaml` from the template, have the change plan written and confirm it.

```sh
# from your project, with this repository cloned next to it
mkdir -p .claude/skills && cp -r ../spirale/.claude/skills/spirale .claude/skills/
# optional: the handoff kit (merge settings.json if you already have one)
cp -rn ../spirale/.claude/commands ../spirale/.claude/hooks ../spirale/.claude/settings.json .claude/
$EDITOR .claude/skills/spirale/project.md

git switch -c spirale
claude            # then: /spirale           (one iteration)
sh .claude/skills/spirale/templates/loop.sh   # autonomous loop, one session per iteration, until STOP
                  #   or, in a session: /loop /spirale   (a few iterations to watch: the context grows)
mkdir -p .claude/agents && cp ../spirale/.claude/skills/spirale/templates/claude/agents/*.md .claude/agents/   # one subagent per tier, with its step limit

# with opencode instead
mkdir -p .opencode/agents && cp ../spirale/.claude/skills/spirale/templates/opencode/agents/*.md .opencode/agents/
cp -rn ../spirale/.opencode/commands ../spirale/.opencode/plugins .opencode/   # optional: handoff kit
SPIRALE_AGENT=opencode sh .claude/skills/spirale/templates/loop.sh

# with pi instead: the skill copied above, the agents of Claude Code, and the extension (subagents, web, handoff note)
mkdir -p .agents/skills && ln -s ../../.claude/skills/spirale .agents/skills/spirale   # pi does not look in .claude/skills
mkdir -p .claude/agents && cp ../spirale/.claude/skills/spirale/templates/claude/agents/*.md .claude/agents/
mkdir -p .pi && cp -rn ../spirale/.pi/extensions ../spirale/.pi/prompts .pi/
ln -s ../.claude/agents .pi/agents          # the same agent files as Claude Code
pi install npm:@tintinweb/pi-subagents      # runs the subagents
pi                # trust the project, then: /skill:spirale
SPIRALE_AGENT=pi sh .claude/skills/spirale/templates/loop.sh

python3 .claude/skills/spirale/templates/check.py --context       # where the loop stands, on one page
python3 .claude/skills/spirale/templates/check.py --context Q12   # every line that cites an entry
python3 .claude/skills/spirale/templates/check.py                 # mechanical check
```

**One installation for every project.** The skill can live among the user's skills, as a link to this repository: it works in every project on the machine and is updated by `git pull`, new files included. Only the project's own files stay in the project: `project.md`, and `criteria.md` if it differs, next to `state.md`. The skill and the check script look for them there, then in the project's `.claude/skills/spirale/`, then in the skill. In the commands above `.claude/skills/spirale` becomes `~/.claude/skills/spirale`.

```sh
# once per machine
ln -s /absolute/path/spirale/.claude/skills/spirale ~/.claude/skills/spirale
# in every project
mkdir -p docs/spirale && cp ~/.claude/skills/spirale/project.md docs/spirale/   # then fill it in
```

In Claude Code the user's skill wins over the one with the same name in the project: a copy left there is no longer used, except for its `project.md` and `criteria.md`. An update takes effect everywhere at once: do it between iterations.

**Upgrading a project's copy.** Copy the new files over the old ones except `project.md`, which is yours: compare it with the new template and take the new rows. Do the same with `openspec/config.yaml` and the header of `state.md`, which were copied from the templates; then run the check script, which warns if the review threshold written there is that of an earlier version. For pi, from 1.19 or earlier, also replace `.pi/extensions/spirale.ts` and the agent files in `.claude/agents/`, add the link `.pi/agents` and install the package, as above; Claude Code ignores the new fields of the agent files.

The Italian version of the skill, with Italian file names and templates, is in `it/.claude/skills/spirale/`.

### Example: a new project

An invented project: an archive of scanned invoices with search. Three prompts in a normal session, then the loop.

```text
Write docs/architecture.md from .claude/skills/spirale/templates/spec.md.
Scope: an archive of scanned invoices for a small firm, searchable by supplier, date and text.
Principles: the data stays on the firm's server; one person must be able to run it.
Out of scope: accounting, electronic invoicing.
Mark every technical hypothesis [to verify] and choose no technology I have not named.
Then ask me what is missing to write the success conditions.
```

```text
Fill in .claude/skills/spirale/project.md for this project: no reference to replicate,
no LLM, a user interface, prototypes in Python with uv and Podman.
Ask me what you cannot know: spending, models, the end-to-end run.
```

```text
/spirale
```

The first `/spirale` only initializes: every `[to verify]` becomes a backlog entry with its risk, and missing success conditions come back as a U question. Run it once or twice more and read the commits, then start the loop.

When the loop stops it presents the U questions and the commitment review. Answer in plain words, and steer with a targeted iteration when you want a question taken first:

```text
U2: yes, as you recommend. U4: no, the text recognition must work offline: record it as a principle.
I confirm review R01.
```

```text
/spirale how long does text recognition take on 10,000 pages on this machine?
```

### Example: an existing project

The code already exists and a new activity carries a technical uncertainty. An invented case: a web application in production, to which an Excel export of reports of 500,000 rows must be added. The specification covers the new activity, not the whole product:

```text
Write docs/architecture.md from .claude/skills/spirale/templates/spec.md.
Scope: export of reports up to 500,000 rows to Excel.
Describe the existing architecture only where the export touches it, reading the code,
and mark those statements [documented: path of the file]. Every choice of the new part is [to verify].
Principles: no new service to operate; the export must not slow down the interactive pages.
```

Then `project.md` as above, with "Reference to replicate: no" (the existing code is where the feature lands, not a system to replicate), and `/spirale` to initialize. From there, each new activity is one of three prompts:

| The activity | Prompt |
| --- | --- |
| has a technical question | `/spirale can the export run in the web process within 512 MB?` |
| is a new requirement, after LCA | `New requirement: the export in PDF too. Record it as an entry and say which principles and decisions it touches.` |
| has no technical uncertainty | none for the spiral: an OpenSpec change directly |

With the first the skill adds the entry to the backlog and settles it in that iteration. With the second it puts the entry in "After LCA", or opens an increment if the requirement contradicts a principle or a proven decision.

**The handoff kit** is independent of the skill. `/handoff` updates `HANDOFF.md`, a short note that says where the work stopped; a SessionStart hook (`.claude/hooks/handoff-start.sh`, needs `jq`) loads it at every session start, with the git state. For opencode the same command and a plugin are in `.opencode/`; for pi the same command is in `.pi/prompts/` and the extension in `.pi/extensions/` loads the note with the same script.

## What the first projects taught

The method was used on three projects. The first went from specification to product in eighteen days: 108 iterations, 86 prototypes, 54 archived changes. When a project closes a milestone, its proposals for the method come back here with their evidence and, if they hold, enter the skill in both languages. The skill carries its version at the top (now 1.22).

| Observed | Corrective | Version |
| --- | --- | --- |
| An unwritten principle gets violated; the backlog went from 19 to 58 questions in a day; the person cannot follow fifty iterations | success conditions, milestones, risk priorities, commitment reviews | before 1.2 |
| Checks on the data used to calibrate; "partial" as a comfortable verdict; `state.md` that only grows | criterion in points, calibration apart from validation, adversarial reviewer, state archive, check script | 1.2 |
| After LCA nobody kept the pace: nine changes without a review, a review confirmed twenty hours late | review tied to the count of archived changes, bench of the run declared, success conditions measured | 1.3 |
| The reviewer arrives when the run is done; the last change gathers everything | criterion review before the run, scope of the verdict, seed register, a change for the run alone | 1.4 |
| IOC reached, then the first usage test refuted the interface; same code, 3 to 6 cases out of 6 | usage test, two modes, exit criterion for improvement cycles, rules for non-deterministic measures | 1.8 |
| Criterion reviews fixed the criterion every time; a fresh reviewer tripled the findings of a coherence review | criterion before the code in changes, coherence reading open to a reviewer, subagents of the project | 1.9 |
| The files of the method were the main cost of every start | journal in month files, reading by ID with `--context`, short briefs, time limits | 1.10 |
| Three late flaws in four came from the bench; one change in three fixed another | bench on the product's path and at its scale, dry run before archiving, `session-cost.py` | 1.11 |
| Subagents read three quarters of the tokens; a step limit written in the brief was passed by two delegations out of three | step limit per delegation, enforced by the harness; one session per iteration | 1.13, 1.14 |
| After LCA the pace was set by reviews, checks and consolidation of cosmetic leftovers more than by new functions (the person's decision to cut development time) | coherence review every five archived changes, polish in one block at the end of the increment, up to three changes in parallel in worktrees, criterion review and independent check only where mandatory, tests in proportion | 1.16 |
| Small, clear flaws were confirmed with model runs, bench measures and mutant campaigns that reading the code made unnecessary (the person's remark) | a clear, contained flaw is fixed at once with one or two targeted tests; runs with the model and measures only for milestones and effects the code does not show | 1.17 |
| 12 runs out of 28 ended `inconclusive`, about eight for the bench, the controls or a busy machine: the review read the criterion, nobody tried the bench | pilot of the bench on throwaway data, before the criterion is final | 1.18 |
| Three forks of a long session each started from about 180 thousand tokens, against 23 thousand for a fresh subagent; the step limit in the brief was passed at least three times; the main session read 83% of the tokens of the refinement | a section on implementing a change with fresh subagents, ready agents with `maxTurns`, a tier for whoever writes the code, a new session per iteration and per change as the default | 1.18 |
| A four-hour measure was put inside a change; the independent checks of two changes found four blocking flaws the tests had missed, by running the code | long measures in a queue outside the changes, the check before the measures, a reviewer that tries to break the code | 1.18 |
| After an upgrade of the skill `state.md` still gave the review threshold of the old version | the check script compares the threshold written in the project with its own; how to upgrade the copy | 1.18 |
| On pi the skill was not even listed, and the harness had no subagents, web tools or loop | support for pi: link, extension with enforced `maxTurns`, loop, session cost | 1.19 |
| On pi a running subagent showed only its step count and last text, with no way to open or steer it | the extension runs the subagents in `@tintinweb/pi-subagents`; the same agent files serve Claude Code and pi | 1.20 |
| A long change: 25-minute subagents with containers and images, 45-minute dry runs at every part, the whole suite before the push (the person's remark); two parallel changes, each green, together broke a closed list; a check in a pipe did not stop a commit; a reboot left empty git objects; the squash erased the order that proved a seed was frozen | only targeted tests in subagents, one run of the whole at the end by the orchestrator, a small change without subagents; rebase as the first step in the worktree, inventory tests after the second merge, cleanup of worktrees and branches; the check's outcome read, not the pipe's exit code; `sync` and repair of the repository; squash by thread with the list of the original commits; read-only reviewer with a patch; formatter within its scope; the run updated with the change that alters identity or permissions of a path | 1.21 |
| A bench of real cases with agent sessions of about fifty minutes: a run after each fix, one lost because a remote source fell halfway (the person: reach the goals in less time) | one run per group of fixes, found by reading the last trace; the fix checked first on the real data without a model; a connectivity probe of the sources before the run; nothing left running | 1.22 |

What the eighteen days measured:

- 25 criterion reviews before the run or the code, all with findings: at least 150 blocking flaws fixed before anything ran.
- 45 independent checks after the run, none without a finding; 4 changed the verdict.
- 20 flaws found after a run or a change had passed them, 15 caused by the bench.
- 23 changes out of 72 born to fix another change.
- 84 questions for the person, 75 decided the same day.

These are counts on one project, not a comparison with another method. The full account of each phase is in the history of this file (`git log -p README.md`).

## Origins

The method is Boehm's spiral (1986–88) run by an agent, applied to the specification instead of the code. It takes the LCO and LCA milestones and the risk exposure from Boehm, throwaway prototypes from the spikes of Extreme Programming, numbered decisions from Architecture Decision Records (Nygard, 2011), and the criterion fixed beforehand from pre-registration in scientific research. Authors and dates are cited from memory.

Its closest recent relatives are spec-driven development (Spec Kit, OpenSpec, Kiro), where the specification is written at the desk with no prototypes behind it, and Karpathy's autoresearch (2026), an autonomous experiment loop that optimizes a single metric and produces code.

What is its own: the specification as a product verified by prototypes, evidence markers on every statement, an explicit boundary between technical autonomy and human decisions, two separate sessions, and the study of a reference system through inventories and differential comparisons.
