# Spirale: evidence-driven design

A method for building a project's specification with an agent, verifying every choice before writing the code.

[![Spirale: the method on one page](docs/spirale.svg)](docs/spirale.pdf)

*The method on one page: [A4 PDF](docs/spirale.pdf) · [SVG](docs/spirale.svg) · with more detail: [A3 PDF](docs/spirale-a3.pdf) · [Italiano](it/README.md)*

The operating procedure is a skill for Claude Code, in `.claude/skills/spirale/`: copy it into your project, fill in `project.md` and launch it with `/loop /spirale`. It runs in opencode too, which reads the same folder: the section "Harness" of `project.md` says how each agent stops the loop, launches subagents and loads the handoff note. See [Starting on a new project](#starting-on-a-new-project).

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
  E -- "every 5 turns, after LCA<br/>at the third archived change:<br/>commitment review" --> P2
  P2 -- "course confirmed<br/>or corrected" --> A
  E -- "LCA: no open A question,<br/>every decision backed,<br/>end-to-end run" --> Z(["Specification ready<br/>for implementation"])
  Z -- "change plan" --> O(["OpenSpec:<br/>change → code → IOC"])
```

An agent works in a loop, one question at a time. On each turn it picks the riskiest question still open, settles it with evidence (a small prototype, a primary source, the study of a reference system) and updates the specification. The person decides scope, principles, requirements and spending; the agent decides the technical choices. The loop ends at a declared milestone, when the specification is ready for implementation.

The product is **the specification**, not the code: prototypes are throwaway and exist only to decide.

**When to use it**

- a new project with many technical uncertainties (architecture, libraries, performance, security);
- the rebuild of an existing system whose functions must be replicated (the "reference");
- a choice between technologies that must be justified with measurements and sources, not preferences.

**When not to use it**

- small changes to code already in production and covered by tests;
- product or market questions, which no technical prototype can answer;
- projects whose specification is already decided and only needs implementing: there you start straight from OpenSpec.

## Principles

1. **Evidence before opinions.** Every technical statement in the specification says where it comes from: a prototype, a source, or that it is still to be verified.
2. **Risk decides the order and the amount of work.** First what, if false, would change the specification the most; a small risk does not deserve a prototype.
3. **Criterion fixed before measuring.** Question, hypothesis and success threshold are written before running and are not changed after seeing the results.
4. **One question per iteration, one commit per iteration.** The loop can be interrupted and resumed at any time.
5. **Minimal, throwaway prototypes.** Each proves one thing, with synthetic data and pinned versions.
6. **Simplifying is worth as much as adding.** Periodic reviews remove what the evidence made unnecessary.
7. **Technical autonomy, human decisions.** Scope, principles, requirements, spending and credentials stay with the person.
8. **A negative result is a result.** "Refuted" and "inconclusive" change the specification as much as "confirmed".
9. **There is a finish line.** The loop does not refine forever: it declares when the specification is ready and stops. An improvement cycle outside the spiral also starts with its exit criterion.
10. **Confidentiality.** No real data in the repository; on real systems only reads, metadata and counts; web searches with generic technology terms only.

## The artifacts

All the state of the method lives in versioned files in the repository: no memory stays in the agent's head or in a chat. The paths below are the defaults; each project declares its own in `project.md`.

| File | Content | Written by |
| --- | --- | --- |
| `docs/architecture.md` | the specification: scope, principles, architecture, numbered decisions D, open questions, out of scope | the agent; scope and principles only on the person's decision |
| `docs/spirale/state.md` | milestones, backlog with the risk of each question (Q), questions for the person (U), accepted risks, change plan, counters | the agent |
| `docs/spirale/state-archive.md` | closed entries and decided questions, moved out of `state.md` at every coherence review and, after LCA, at every archived change, so that it stays light; looked up by ID, never read whole | the agent |
| `docs/spirale/journal.md` | one entry per iteration or per event outside an iteration, append-only, never rewritten; it keeps the last entries, and the older ones move unchanged to `journal/YYYY-MM.md` at every coherence review | the agent |
| `docs/spirale/reviews/R<NN>.md` | commitment reviews: one page for the person at every coherence review | the agent; the person confirms |
| `docs/spirale/reference.md` | where the reference system is, how to access it, what is allowed | the person |
| `docs/spirale/parity.md` | functional inventory of the reference and how the specification covers it; after LCA also how the product covers it (archived changes and specs), updated at every archived change | the agent |
| `docs/spirale/seeds.md` | if the bench is generated from a seed: the seed register, one row per seed and per run with its use (calibration or validation); looked up by seed or by run, not read at start | the agent |
| `prototypes/NNN-slug/` | prototype code, `OUTCOME.md`, a single command to rerun | the agent |
| `prototypes/bench.csv` | if any: the reference bench, that is the data used by several prototypes in a single versioned file (CSV or JSON), with a column that says whether the row is for calibration or validation; prototypes and product tests read it, they do not copy it | the agent |
| `openspec/` | after LCA: the changes (proposal, specs, design, tasks) and the archived behavior specs | the agent, outside the loop; the person confirms |
| `.claude/skills/spirale/` | `SKILL.md` (the procedure, the same for every project) with its six parts read only when needed (`after-lca.md`, `reviews.md`, `bench.md`, `delegation.md`, `two-modes.md`, `sessions.md`), `project.md` (what is specific to the project; its profile says which features the project has, and a "no" row turns off the rules of that feature), `criteria.md` (criteria for technology choices), `templates/` (with `check.py`, the check script, `archive-journal.py` and `session-cost.py`) | the person; it evolves with the lessons |
| `HANDOFF.md` | handoff note between sessions; for milestones, backlog and questions it points to `state.md` | the agent, when the loop stops |

The **check script** (`templates/check.py`, standard library only) checks the mechanical part: iteration counter and journal entries, every `[to verify]` with its entry or an accepted risk, cited D and Q that exist and every D covered, complete `OUTCOME.md` files, validation seeds against the seed register and a seed reused across runs or generators, a `state.md` that keeps growing (it names the largest sections), a `journal.md` or a journal entry over its cap, versioned raw outputs over 500 KB and, after LCA, the change plan, the success conditions in the change that measures them, the changes archived since the last coherence review and the gates of open entries. It exits with 1 on errors. The agent runs it before every commit and at every coherence review. The journal is read on `journal.md` and on its month files together. With `--context` the same script prints what an iteration needs to start (counters, open entries by priority, changes not archived, last journal entries) or, given some IDs, every line that cites them with `file:line`: the procedure reads by ID and opens no archive whole. Without IDs it starts with a `read:` line naming the parts of the skill to read now: `after-lca.md` if LCA is confirmed, `reviews.md` if a review is due or waits, `two-modes.md` and `sessions.md` unless the profile of `project.md` says "no". When the files show a reason to stop the loop (LCA criteria 1–4 met, nothing open and no change left to build, three iterations without progress, a commitment review due while the "LCA proposal" waits), `--context` ends with a `STOP:` line and exits with 3: the harness turns it into its own way of stopping, and an external loop reads the exit code. In this repository the script has its own tests (`python3 tests/test_check.py`): a minimal project on which it must pass and broken variants on which it must fail, in both languages; a new rule in the script comes with its case.

## The loop of one iteration

```mermaid
flowchart TD
  A["0 · Start<br/>reads project, state, journal; integrates messages"] --> B["1 · Choice<br/>the open entry with the highest risk"]
  B -- "every 5 iterations;<br/>after LCA at the third archived change" --> R["Coherence review<br/>simplifies, revises risks and milestones,<br/>writes the commitment review"]
  B --> C["2 · Type and criterion<br/>type of work; question, hypothesis, success threshold"]
  C --> D["3–5 · Work<br/>reference, web research, prototype"]
  D --> E["6 · Verdict<br/>against the criterion; independent check if it matters"]
  E --> F["7 · Specification and close<br/>markers, decisions D, new questions;<br/>state, journal, a single commit"]
  R --> F
  F --> H{"Stop?"}
  H -- "no" --> A
  H -- "LCA milestone" --> S["Proposal to move to implementation"]
  H -- "the person is needed" --> T["Questions and review to confirm"]
```

Each invocation runs one iteration and leaves the repository consistent. Step 7, updating the specification, is the one that counts: an iteration that does not change the specification produced nothing.

## Risk and priority

Every backlog entry carries its risk exposure `RE = Prob. × Imp.`, estimated when it is created and revised at every coherence review.

| | 1 | 2 | 3 |
| --- | --- | --- | --- |
| `Prob.`: probability that the hypothesis is false | sources agree or already proven | hints, but no proof on the case | no evidence |
| `Imp.`: impact on the specification if it is | a line | a section | architecture, principles or several decisions |

| Priority | When | Work |
| --- | --- | --- |
| A | blocks other entries or a milestone criterion, or `RE ≥ 6` | prototype or differential |
| B | `RE` 3 or 4 | research, a prototype if sources are not enough; closed only with evidence, or deferred with the reason |
| C | `RE ≤ 2` | research or a note, no prototype |

Among equal priorities the cheapest entry to test goes first.

## Types of iteration

| Type | When | How | Result |
| --- | --- | --- | --- |
| Inventory | understand what the reference does in an area | reading the code (delegated to a subagent with precise questions), read-only aggregate queries | rows in `parity.md`; gaps become backlog entries |
| Research | choose between technologies or approaches | primary sources, stable version and date, maintenance, licence; always the simplest alternative too | comparison with dated sources, reasoned choice |
| Prototype | verify a technical hypothesis | minimal code on synthetic data | real measurements and a verdict |
| Differential | verify that a behaviour replicates the reference | same input on the reference (or a synthetic reconstruction of it) and on the prototype | outputs compared, cell by cell |
| Coherence review | every 5 iterations; after LCA also at the third archived change (the check script counts them), if that comes first | rereading the whole specification, the risks and the milestones | realigned specification and a commitment review |

Types can be combined (research plus prototype is the most common case); there is still one criterion.

## Criterion, prototype, verdict

Evidence counts only if the success criterion was written before collecting it.

- **Before working**, in `prototypes/NNN-slug/OUTCOME.md`: question, hypothesis and a criterion made of **numbered points**, each measurable with its threshold, with the data used to estimate (calibration) and the data used to check (validation).
- **Strictest reading**: an ambiguous point counts in its strictest reading. A criterion reinterpreted after seeing the data is declared in `OUTCOME.md` and caps the verdict at "partial".
- **Calibration and validation kept apart**: a check on the data used for calibration is "in-sample" and does not count for the milestones. Reference data used by several prototypes live in the versioned bench, one row per datum, marked for calibration or validation. If the bench is generated from a seed, the calibration seeds and the validation seeds are declared in `project.md`, and a validation seed is never used to calibrate. A validation seed whose measure has been read is spent: for later runs it counts as calibration, and the seed register (`seeds.md`, next to `state.md`) says so.
- **Cases and examiner too**: the separation holds for the tasks and for whoever judges, not only for the data. If the measurement uses the same cases it was calibrated on, with new data, the verdict holds for new data and not for new tasks. What judges (expected values, simulated person, script) stays the same between calibration and measurement; if it changes, at least one repetition uses the original.
- **A bench faithful to the product**: the bench triggers the product's guarantees that the measurement touches (checks, contracts, permissions), with the tools of a real person. `project.md` says which it triggers and which not; a guarantee not triggered is a scope limit.
- **A stock of validation cases**: cases get spent like seeds. Every bench has a stock of cases never used; when it no longer suffices for a run, writing new ones comes before the run.
- **Criterion review**: when the run counts for a milestone or a success condition, or the entry has priority A or impact 3, before running a fresh subagent reads the criterion and looks for what would make it pass wrongly (a check that cannot fail, cases already used to calibrate, a changed examiner, a sample too small for the threshold). A flaw in the criterion found before costs a fix; found after, a repetition.
- **The criterion passes its own test**: if it comes from a success condition of the person, before the prototype it is applied to the reference source (it must pass) and to a plainly wrong model (it must fail); if that does not happen, it becomes a U question.
- **Minimal**: one thing proven. No final structure, abstractions or tests beyond the verification itself.
- **Reproducible**: exact versions, synthetic data with a fixed seed, a single command to rerun.
- **External services** in containers in the prototype folder; nothing is left running at the end of the iteration.
- **Time-boxed**: at most three approaches. If none works the verdict is "inconclusive", with the reason.
- **Real output** in the outcome: commands and results shortened, never rewritten.
- **An LLM in the test**: spending cap enforced by code, keys never printed or saved, only synthetic data sent to the model, every tool input logged.
- **Non-deterministic measures** (an LLM agent, a system under load): before fixing, measure the spread with the code unchanged, with at least two runs; instrument before fixing; a fix is credited only if the trace shows it fired, and an improvement within the spread does not count.

**Verdict.** Every point of the criterion gets a yes or a no. "Confirmed" only if every point is yes; "partial" lists the failed points, and each one becomes a Q entry or a risk accepted by the person; the other verdicts are "refuted" and "inconclusive".

**Independent check.** The same agent writes the criterion, runs the test and judges it. When the verdict matters (impact 3, an existing decision revised, a principle touched, a "refuted" verdict, an open priority A entry or a change moved in the plan) the agent first writes its own "verdict before the check" in `OUTCOME.md`, so that the reviewer's usefulness can be measured. Then a fresh subagent rereads criterion, code and output **without knowing the verdict** and gives its own, with an adversarial mandate: it looks for the flaw that would overturn it (a case not tested, a check that cannot fail, calibration data used as validation). For impact 3 the reviewer is a human or a model from a different family, if `project.md` names one. The flaws found and what changed are recorded in `OUTCOME.md`. An unresolved disagreement turns the verdict into "partial".

**Scope of the verdict.** The flaws the reviewer finds are of two kinds. A counting flaw (a wrong number, a script that checks less than it claims) is fixed. A scope flaw says the run proves less than the question asks: same cases to calibrate and to validate, a changed examiner, fixes tested outside the product, a sample at the edge of the threshold. Either the measurement is repeated without it, or it goes in the "Scope" line of the verdict, with the Q entry that closes it. A reviewer in agreement is not enough: for a milestone or for the measure of a success condition, a verdict with a scope limit counts as "partial" until the entry is closed or the person accepts the risk. The commitment reviews count the checks by kind: how many in agreement, how many with counting flaws, how many with scope limits, and how many criterion reviews fixed the criterion before the run.

**Delegation and model tiers.** Judgement stays with the session's model; long, well-bounded work can go to a subagent on a cheaper model. `project.md` maps three tiers (cheap, middle, main) to models and tasks to tiers. Reading the reference, web research and, once the criterion is written, writing and running the prototype may go to a lower tier. The choice of the question, the criterion, the verdict, the update of the specification and the decisions of the reviews stay with the main agent; the reading of a coherence review may go to a fresh reviewer. The criterion review, the independent check and that reading never use a weaker model: a weaker reviewer agrees more easily. Roles that come back (reviewer, measurer, an area of the product) are defined once as subagents of the project, with the standing limits already written, so the brief says only the task. A subagent starts with no context, so only long work is delegated, and what the check script can do is not given to a model. The brief is short (the task, IDs and paths, what to return: not the text of files the subagent can open), and a subagent is watched every 15–20 minutes instead of awaited for hours. Before using a delegated result the agent spot-checks it (a few `file:line`, the source that decides the choice, the prototype's command rerun; for delegated implementation it reruns the tests itself). The journal records every delegation as used, corrected or redone, and the commitment reviews count them per task: two corrected or redone since the previous review move that task one tier up.
Sections of `OUTCOME.md`: question; hypothesis and success criterion in points; research (sources with URL and date); prototype (command, environment); results; verdict, with the verdict before the check, the failed points and the scope; independent check; impact on the specification; new questions.

## Updating the specification

Edits are surgical and leave a trace.

| Marker | Meaning |
| --- | --- |
| `[to verify]` | hypothesis not yet proven: it has a backlog entry |
| `[verified: P-NNN]` | proven by a prototype, with measurements in `prototypes/NNN-*/OUTCOME.md` |
| `[documented: source]` | verified on sources only |
| `[provisional: awaiting decision]` | temporary choice on a question that belongs to the person |

- **Refuted hypothesis**: the section is rewritten with the chosen alternative; the old text does not stay next to the new one.
- **New technical choice**: a row in the decision log (`D<n>`, decision, why, pointer to the prototype). A revised decision updates its row, and the journal says what changed and why.
- **New questions**: in the specification and in the backlog, with their risk.
- **Status at the top**: "draft N" and date.

Whoever opens the specification sees at once what is proven, what is decided and what is still a hypothesis.

## Milestones and commitment reviews

The loop generates questions faster than it closes them: without a finish line it never ends. The specification has two milestones, recorded at the top of `state.md`; a third, IOC, closes implementation (next section).

- **LCO, objectives.** Scope, principles, out of scope and **success conditions** confirmed by the person. Success conditions say what must be true for the project to succeed for each stakeholder: they make explicit the principles the loop would otherwise not see. If the product has an interface, at least one condition is about its use: it becomes a backlog entry with its risk, and an interface prototype is built only if the risk justifies it. Success conditions are numbered (`CS1`, `CS2`…) and carry their measure in the specification: at LCA each one has a test, a bench or a run `P-NNN`, or else an accepted risk.
- **LCA, architecture.** The specification is ready for implementation when all of these hold:
    1. no open question of priority A;
    2. no architectural `[to verify]` without an entry or an accepted risk;
    3. every decision D backed by a prototype, a source or a decision of the person; a D born inside a change, by the tests of that archived change;
    4. an end-to-end run with the production model, on the bench declared in `project.md` (cases, runs per model, admission threshold, data or seeds for calibration and validation), with verdict "confirmed" (or "partial" if every failed point is an accepted risk), and at least one check on data not used for calibration or a real-world run, or else an accepted risk; a run on a bench smaller than a success condition's is itself an accepted risk; the verdict counts for the milestone only with full scope;
    5. the latest commitment review confirmed.

Every unmet criterion has a backlog entry that closes it. An **accepted risk** is a row of the "Accepted risks" section of `state.md` (risk, what it touches, date), which the agent writes only after the person has answered: mentioning the risk in a review is not enough. Once criteria 1–4 are met the loop stops and proposes implementation; questions that come up later go in "After LCA" and do not block.

**New entries after LCA.** Every new entry states which principles P, decisions D or evidence (P-NNN) it touches. If it contradicts none of them it goes in "After LCA". If it contradicts one, it cannot stay there: either it becomes priority A and reopens LCA (criterion 1 turns false again), or it joins a later **increment**. Every A or B entry in "After LCA" says in its text before which change it must close: a change archived with that entry still open is an error of the check script. After LCA, criterion 1 is read on the entries of the LCA perimeter: a new A entry does not reopen it, if it contradicts nothing, but keeps its gate.

**Increments.** A feature that changes principles or proven decisions is gathered into an increment with its own milestones: an LCO (the increment's scope confirmed by the person) and an LCA with the same five criteria, limited to the increment's entries. The increment is refined with the same loop, once the implementation of the previous milestone has given it a base; the milestone already reached stays valid for what it covers. An increment with no technical uncertainty says so ("no A or B entry") and the person confirms it: no milestone is marked reached without its criteria. When an increment opens, every criterion of its milestones gets at once the entry or the U question that closes it, the end-to-end run included; its changes enter the plan at its LCA, and it closes with its own IOC.

**Commitment review.** At every coherence review (every five iterations; after LCA also at the third archived change, if that comes first; a targeted iteration can postpone it once only) the agent writes one page for the person: what changed, the five main risks left, the pending questions, the state of the milestones and of the accepted risks, the proposal for the next turn. The person confirms or corrects the course. At most one review stays pending. When the next one is due, the loop stops if the pending one has open U questions, is the "LCA proposal" or proposes a change of course; otherwise the new one replaces it and carries over its changes, but once only: if the replacement is still pending too, the loop stops. So the loop never drifts more than two reviews away from what the person has seen, and silence confirms nothing: the choices stay provisional.

**After LCA the count of changes keeps the pace.** A counter at the top of `state.md` says how many changes have been archived since the last coherence review. At the third the check script warns: the next action is the review, before proposing other changes; from the fourth on it gives an error. A commitment review speaks of the state it was written in: if, when the person confirms it, changes have been archived or decisions or questions have appeared in the meantime, the agent adds "Updated on <date>" at the top of the page with the list of what changed, and the confirmation holds for the updated page. Every commitment review reports the measures: lines and bytes of the specification and of `state.md` against the previous one, and the independent checks, counted by kind.

## From LCA to code: OpenSpec

At the LCA milestone the spiral has decided the architecture, not the detailed behavior. Implementation proceeds by **changes** with [OpenSpec](https://github.com/Fission-AI/OpenSpec): each change has a proposal, behavior specs (requirements and scenarios), a design and tasks; when it is archived, its specs enter `openspec/specs/`. The two tools hand work to each other; they do not overlap.

| | Spirale | OpenSpec |
| --- | --- | --- |
| Question | which architecture holds? | what must this change do? |
| Unit | question Q → evidence → decision D | change → specs → code |
| Proof | throwaway prototype, `OUTCOME.md` | scenarios checked by the product's tests |
| Writes | specification, `state.md`, journal, `prototypes/` | `openspec/`, product code |
| Does not touch | `openspec/` and the product code | scope, principles and decisions D |

**The change plan.** Once LCA is confirmed, the agent writes in `state.md`, section "Implementation", the ordered list of changes that build the architecture. Each row says which decisions D and entries Q it covers: a D that no change covers, and that nobody has deferred, is a piece of architecture that will not be built. The same holds for the success conditions: each one sits in the change that measures it on the product, or is an accepted risk, and the check script gives an error on the uncovered ones. The person confirms the plan and gives the go-ahead; how far the agent goes on its own (the plan only, plan and implementation, or up to release, with commits, pushes and a spending cap) is set in the "Autonomy after LCA" section of `project.md`, and if that is missing it stops at the plan. Behavior specs are born with the changes: the specification is not converted in bulk. The plan stays **coherent** if every change uses only what it and the changes it depends on build, and every open entry Q sits in the change that writes the code it touches: the agent checks it again at every coherence review and before proposing each change, with the check script for the mechanical part.

**The loop of one change.**

1. **Proposal.** It cites the D, P and Q it implements and its row in the plan. It does not reopen choices already proven. It lists the U questions it leaves open and the provisional choices it adopts.
2. **Specs.** Requirements a test can check; they describe a behavior, they do not choose the architecture.
3. **Design.** It takes the choices from the specification and the `OUTCOME.md` files by citing them. Local choices stay in the design; a choice that binds other changes becomes a D row in the specification, which names the change that depends on it; what binds a single change stays in the design or in the behavior specs. A Q entry of priority C may be closed in the design; one of priority B only with evidence, or it is deferred with the reason. A change that touches a guarantee, a number or data writes here its acceptance criterion in numbered points, before the code, and a fresh subagent reviews it; the new tests are first run on the code as it was, where they must fail. The criterion covers only what the change can break (measurable points on the guarantees it touches), not a second specification: about 40 lines as a guide, beyond that the design says why.
4. **Build and archive.** Prototypes are evidence, not foundations: the product code is written from the specs, not copied from `prototypes/`. On archive, every D the change cites is compared with the code written and its row is updated where they differ; the plan and the Q entries in `state.md` are updated, and what enters the specification carries its marker: the specification stays true. Before archiving, unfinished tasks are either completed or handed to a named change, and the design records the outcome of the criterion point by point; runs that share a resource are made one after the other. The archiving moves closed entries and decided questions to `state-archive.md`, updates the product coverage in `parity.md` if the change touches a function of the reference, and adds one to the counter of archived changes.

**The change of the run.** The change that carries the run of a milestone (IOC, or the LCA of an increment) contains only the run: bench, criterion, measures. Fixes to the product and leftovers of earlier changes go in a consolidation change that comes before it; the criterion is written with the product frozen. If the run fails, the fix is another change and the run is repeated with new validation data. This way the last change does not become the place where everything still open ends up, and whoever fixes the product does not do it while looking at the run. The script warns when a change not yet archived gathers more than five open Q entries.

**Back to the spiral.** A change stops and hands over in three cases.

| What comes up | Where it goes |
| --- | --- |
| a technical uncertainty that changes what gets built and that the design cannot settle with the existing evidence | a Q entry in "After LCA" and one iteration (`/spirale <entry>`), with its own journal entry and its own commit before the archiving; the design cites the `OUTCOME.md` |
| a principle P or a decision D that does not hold | the entry rule: priority A and LCA reopened, or an increment |
| a product choice | a U question for the person |

This way "evidence before opinions" also holds during implementation: a risk is not settled at the desk inside a design.

**Events outside an iteration.** After LCA much of the work happens outside iterations: a decision of the person, the confirmation of a review, the archiving of a change, a correction of the plan. Each one leaves an "event" entry in the journal with "Touches: …" and updates D, U questions and plan, without counting as an iteration. A decision of the person that binds only the implementation updates its D row; it becomes an increment or reopens LCA only if it touches a principle, the scope or a run already made. Here too what enters the specification carries its marker: `[to verify]` with an entry, or the source. The event of an archived change lists the provisional choices it implemented (the U questions still open): they come first in the next commitment review. The handoff note is rewritten at every stop, also in autonomous mode, and does not grow: the details of the changes stay in the journal.

**The coherence review after LCA.** It has one more step: the specification stays architecture. What the archived behavior specs already define leaves the specification, unless it is a decision or a constraint between changes: the pointer to the spec stays. So "simplifying counts as much as adding" can be read in the measures the commitment review reports.

**IOC, operational capability.** The third milestone closes implementation the way LCA closes the specification: every change in the plan archived or deferred by the person; no open priority A entry, or an accepted risk; the end-to-end run of LCA criterion 4 repeated on the product instead of on prototypes, with the same bench and the same threshold; every success condition measured on the product, or an accepted risk; the person's confirmation. An increment does not wait for IOC: it states which archived changes it builds on and is refined once they exist. For the increment, `openspec/specs/` is what the reference was for the first turn: the existing behavior to start from.

**Usage test.** If the product has an interface, IOC also requires a person of the usage stakeholder to carry out the main tasks on the product and call it usable. The test does not wait for IOC: as soon as a page can be used, the person tries it. Every milestone checks the specification and the numbers; without this test none checks that the product can be used.

**Two modes.** The heavy mode (changes, runs with the criterion written first, reviews) protects guarantees, numbers, data and security. For the interface, the user experience and an agent's behavior the project can declare a light mode in `project.md`: direct changes with the tests they need, an always-on instance for the person (automated tests and measurements run on a disposable one), a short loop with them and a single living list of defects. An improvement cycle in light mode starts with an exit criterion the person confirms (measures, thresholds, consecutive runs, what must not get worse, a cap) and stops if three rounds of fixes do not move the measure. The rules are in `two-modes.md`.

The OpenSpec configuration that carries these rules into every artifact is in `templates/openspec-config.yaml`.

## Limits of autonomy

The agent asks no questions during an iteration: it makes the technical choices on its own, records product choices as questions and carries on with a provisional choice.

| The agent decides | The person decides |
| --- | --- |
| libraries, versions, formats, protocols, configuration | scope, principles, what is out of scope, success conditions |
| structure of components and files | functional requirements of the reference to keep or drop |
| risk and order of entries, new entries | any spending and the use of credentials |
| verdicts | confirmation of commitment reviews, accepted risks, merge and push |

- **Question for the person** (`U<n>` in `state.md`): the question, the recommendation with its reason, the provisional choice adopted in the meantime, the date.
- **Stopping the loop**: LCA milestone reached; no open entry; a commitment review due with the previous one pending and not replaceable; three iterations in a row without progress; a problem that needs the person. On stopping the agent updates the handoff note, which points to `state.md` for milestones, backlog and questions instead of copying them, and presents the pending questions and review.

## Multiple sessions in parallel

The method works best with two sessions in separate roles: one runs the loop and owns the repository, the other acts as director with the person. The director finds what the loop does not see, because it looks at the specification from outside. The executor can also be a subagent the director launches: the rules are the same.

| | Executing session | Directing session |
| --- | --- | --- |
| Launch | `/loop /spirale` | a normal conversation with the person |
| Writes to the repository | yes, one commit per iteration | only its own files and the events of the decisions the person takes with it, with commits limited to those files |
| Tasks | iterations, prototypes, specification | explaining the state, looking for gaps, doing research, collecting the person's decisions |

Practical rules:

1. The director leaves no modified files in the working tree: either it touches nothing, or it commits its own files right away. A dirty tree stops the next iteration.
2. Every message to the executor is self-contained: context, the person's decision with its date, the backlog entry with type and measurement criteria, sources already consulted.
3. The executor integrates messages at the start of the next iteration, in its own commit.
4. A decision the person takes with the director is recorded by the director itself, as an event, and counts as decided. One that travels only in a message stays provisional until the director records it or the person confirms it in the executing session. Spending and credentials never travel by message.
5. The director verifies the result on journal, backlog and git, and reruns the tests of delegated work itself, not on someone's word.
6. Operations that rewrite history or rename the skill are done with the loop stopped.

## Starting on a new project

Almost all the human work is at the beginning.

- [ ] Write the initial specification: scope, principles, glossary, rough architecture, out of scope; every technical hypothesis marked `[to verify]`.
- [ ] Write down **all** the principles that matter, even the ones that seem obvious, and the success conditions: the loop optimizes only what it finds written.
- [ ] Copy the `.claude/skills/spirale/` folder of this repository into your project and fill in `project.md`: profile (reference, LLM, bench from seeds, multiple sessions, two modes, interface), paths, sections of the specification, branch, confidentiality, prototype environment, authorized models (including a reviewer from a different family, if there is one), models per task for delegated work, definition of the end-to-end run (bench, cases, runs per model, admission threshold, data or seeds for calibration and validation, guarantees the bench triggers, stock of validation cases), ways of working, autonomy after LCA.
- [ ] If there is a system to replicate, fill in `reference.md`: where sources and instances are, how to access them read-only, what is forbidden, which anonymous names to use for them.
- [ ] Create the working branch.
- [ ] Launch a single iteration: it initializes milestones, backlog and journal.
- [ ] Watch one or two complete iterations, with the check script reporting no errors, then start the loop.
- [ ] Confirm the commitment reviews and answer the U questions; at the LCA milestone, review the specification and merge.
- [ ] After LCA: `openspec init`, fill in `openspec/config.yaml` from the template `templates/openspec-config.yaml`, have the change plan written (`/spirale`) and confirm it.

```sh
# from your project, with this repository cloned next to it
mkdir -p .claude/skills && cp -r ../spirale/.claude/skills/spirale .claude/skills/
# optional: the handoff kit (merge settings.json if you already have one)
cp -rn ../spirale/.claude/commands ../spirale/.claude/hooks ../spirale/.claude/settings.json .claude/
$EDITOR .claude/skills/spirale/project.md

git switch -c spirale
claude            # then: /spirale           (one iteration)
                  #   or: /loop /spirale     (autonomous loop, one session)
sh .claude/skills/spirale/templates/loop.sh   # autonomous loop, one session per iteration (claude -p), until STOP
# with opencode instead: the tier agents and the kit, then the external loop
mkdir -p .opencode/agents && cp ../spirale/.claude/skills/spirale/templates/opencode/agents/*.md .opencode/agents/
cp -rn ../spirale/.opencode/commands ../spirale/.opencode/plugins .opencode/   # optional: handoff kit
SPIRALE_AGENT=opencode sh .claude/skills/spirale/templates/loop.sh   # the same loop, with opencode run
cat docs/spirale/state.md           # milestones, backlog, pending questions
ls docs/spirale/reviews/            # commitment reviews to confirm
tail -30 docs/spirale/journal.md    # latest iterations
python3 .claude/skills/spirale/templates/check.py --context       # where the loop stands, on one page
python3 .claude/skills/spirale/templates/check.py --context Q12   # every line that cites an entry
python3 .claude/skills/spirale/templates/check.py   # mechanical check of state, journal, specification and outcomes
```

The Italian version of the skill, with Italian file names and templates, is in `it/.claude/skills/spirale/`.

## The handoff note

The loop can stop and restart across sessions, so the repository also carries a small handoff kit, independent of the skill:

- **`/handoff`** (`.claude/commands/handoff.md`) updates `HANDOFF.md`, a short note in the repository root that says where the work stopped: state, git, what is running, next steps, decisions, commands to resume. It checks the real state instead of copying the previous note, keeps the note short and free of secrets, and commits it alone.
- **A SessionStart hook** (`.claude/hooks/handoff-start.sh`, wired in `.claude/settings.json`) loads the note into the context at every session start, with the git state and a warning when the note is older than the last commit or has grown too long. It needs `jq`.

Copy the three files along with the skill. If your project already has a `.claude/settings.json`, merge the `SessionStart` entry into it instead of overwriting the file. For opencode the kit is `.opencode/commands/handoff.md` (the same command) and the plugin `.opencode/plugins/handoff-start.ts`, which runs the same hook script (copy `.claude/hooks/` too) and adds its output to the system prompt of every session that is not a subagent's; it uses the plugin API of opencode 1.x. The skill updates the note when the loop stops; `/handoff` is for when you close a session yourself.

## Feeding lessons back

The method improves with the projects that use it. When a project closes a milestone (LCA, IOC or an increment's), the proposals for the method are written in a file of the project, with the evidence behind them, and come back to this repository: here they are assessed and, if they hold, they enter the skill in both languages. The skill carries a version line at the top (now 1.14), so every project knows which version of the method it was run with.

## Experience on the first projects

On the first project, in one day the loop took the specification from draft 1 to draft 57.

| Measure | Value |
| --- | --- |
| Iterations | 55 |
| Prototypes | 44 |
| Verdicts | 28 confirmed, 8 partial, 7 refuted, 1 research-only decision |
| Coherence reviews | 10 |
| Technical decisions recorded | 33 |
| Questions closed / open | 45 / 13 |
| Questions for the person | 16 |
| LLM spending in the first test with a real model | $0.065 for 3 runs |

**What worked**

- Refutations avoided costly mistakes: the database's security lockdown was not enough on its own (sandbox redesigned on three levels), an extension's read-only mode let writes through (a read-only user made mandatory).
- The criterion fixed beforehand made uncomfortable results acceptable, such as "equal" instead of "better" when comparing two ways of representing knowledge.
- The separate director found gaps the loop did not see: an extraction that replicated customers' databases, no test with a real LLM, Excel sources never studied at the semantic level.

**Limits and lessons**

- **An unwritten principle gets violated.** The loop had chosen to copy whole tables because it was fast; the principle "minimal extraction" was needed, and the person added it. Hence the success conditions.
- **Without a finish line the backlog grows.** From 19 to 58 questions in one day: every answer opens questions. Hence LCA and risk-based priorities.
- **The person falls behind.** Fifty iterations in a few hours are more than anyone can follow. Hence the commitment reviews.
- **The agent judges itself.** The same model for criterion, test and verdict, and subagents of the same family. Hence the independent check and the run with the production model.
- **Evidence, not statistics.** Small synthetic benches and a single run per variant: strong hints, not measurements.
- **The specification is verified, not the implementation.** The real code still has to be written and tested.

The correctives (computed risk, milestones, commitment reviews, independent check) were introduced at iteration 55: they have not yet been tested over a whole loop.

**The second project**

The method was then used on a second, small project, from specification to implementation. Read together, the two experiences show limits that the first project alone did not reveal:

- **Coherent specification, unvalidated product.** The specification was coherent and traceable, but the product had not been validated against external data.
- **In-sample checks.** Checks were run on the same data used for calibration.
- **"Partial" as a convenient verdict.** The "partial" verdict became a comfortable middle ground instead of a list of failed points to close.
- **Reviewers always in agreement.** The independent reviewers always confirmed the agent's verdict, but they were useful for finding flaws in the tests.
- **Work outside iterations without rules.** After LCA many activities (decisions, confirmations, archiving, plan corrections) happened outside iterations, with no rules and no uniform trace.
- **Unbounded state.** `state.md` kept growing, with closed entries and ever longer rows.

Hence the correctives of version 1.2: a criterion in points and the strictest reading, calibration kept apart from validation, a verdict before the check and a reviewer with an adversarial mandate, accepted risks in writing, events outside iterations, the state archive, the versioned bench and the check script. They are calibrated on these two cases; the first project then put them to the test in the phase after LCA.

**The first project, after LCA** (28–30 November 2026, method 1.2). With the go-ahead for implementation in autonomy, the plan reached 14 archived changes out of 17 in about two days, 9 of them in nineteen hours without a review: 331 tasks out of 333 completed, about $3 of model spending against a cap of $20. The return to the spiral from the changes worked (five prototypes requested by a change, two refutations that changed the design before real data, no B entry closed without evidence). The pace of the method broke, because after LCA no procedure kept it:

| Measure | Value |
| --- | --- |
| Changes archived since the last coherence review (rule: three) | 9 |
| Decisions born inside changes without an overall reread | 46 out of 102 |
| `state.md` with closed entries never archived | 105 KB, 97 closed Q rows out of 133 |
| Specification after LCA | +42% in lines, +73% in bytes |
| Between a commitment review written and confirmed | 20 hours, 9 changes |
| Complete run at LCA (minimal bench) and on the product (full bench) | 2 out of 2 and 4 out of 8 |
| Independent checks: agreeing on the verdict, with flaws found | 8 out of 8, 8 out of 8 |

- **After LCA nobody keeps the pace.** The review "at the third archived change" lived only in the skill, which after LCA is called on request: nine changes and five targeted iterations without a review. The script's warning stopped nobody.
- **The person reconfirms the past.** A commitment review confirmed twenty hours later described a product that no longer existed; the U questions were decided after the changes implementing them were archived.
- **State and specification only grow.** The state archive depended on the review; the specification absorbed the details of nine changes.
- **The LCA run measures little of the product.** One KPI, six tables, two runs declared LCA 4 met; on the full bench the product did not pass the admission threshold.
- **Success conditions have no measure.** Four conditions confirmed at LCO, none with a test or a bench; the parity inventory was not touched again after implementation began.
- **The reviewer agrees and finds flaws.** Eight verdicts out of eight confirmed, eight times real flaws, and no reviewer on the refutation that opened an A entry.

Hence the correctives of version 1.3: the review tied to the count of changes (warning at the third, error from the fourth), the state archive at every archived change, a confirmation that holds for the state described, the bench of the run declared in `project.md`, success conditions numbered and measured, the independent check extended to refutations, the review that brings the specification back to architecture and measures its size, gates for the entries opened after LCA.

**The first project, towards IOC** (November 30 – December 2, 2026, method 1.3). The correctives of 1.3 held: the overdue review was done and the counter restarted, `state.md` went from 105 to 35 KB, a commitment review was confirmed on the updated page, the missing check on a refutation was made up and corrected a count. With 15 changes archived out of 17 and the IOC run ahead, limits came up that concern the quality of the run more than the pace:

| Measure | Value |
| --- | --- |
| Independent checks since the previous review: in agreement, with flaws found | 7 of 7, 7 of 7 |
| Run on the full bench after the fixes | 7 of 8, "confirmed"; fixes calibrated on the same four cases as the measurement, examiner made more lenient, fixes applied outside the product |
| Validation seeds spent and not recorded | 1 |
| Last change in the plan | 8 open Q entries, 6 with a gate, 11 capabilities modified together with the IOC run |
| Success conditions still to measure | 7 of 13, 2 without a change |
| Script warnings left after the review | 3, none fixable with a reasonable action |

- **The reviewer arrives when the run is done.** It receives a frozen criterion and confirms the verdict to the letter; the flaws it finds are about what the criterion does not prove, and by then they end up in a B entry while the milestone stays "yes".
- **"In agreement" separates nothing.** Every check in agreement and every one with flaws: the measure does not tell a wrong number from a run that proves less than it claims.
- **Calibration and validation kept apart only for the data.** A new seed changes the data, not the tasks nor whoever judges.
- **The last change gathers everything.** Every change left its leftovers to the next; the last one carries fixes, leftovers and the run of the milestone together.
- **Success conditions are not in the plan.** They had a declared measure, but nothing checked that a change would make it: two came up as "outside this change" in the proposal of the last one.
- **A warning that cannot be cleared gets ignored.** The row length thresholds never held, because the definition of a question has no other place to live.

Hence the correctives of version 1.4: criterion review before the run, scope of the verdict kept distinct from the reviewer's agreement, calibration and validation kept apart for cases and examiner too, a seed register checked by the script, the change of the run that contains only the run, success conditions in the change plan, row length thresholds removed and the old journal format excluded with `--journal-from`.

**The first project, after IOC** (December 3–11, 2026, method 1.7). IOC was reached with every criterion met. The next day, the person's first usage test refuted the product on the interface side: immature, without feedback, slow. The person decided to keep the heavy method only for guarantees, numbers, data and security, and to work in a light mode on the interface, the user experience and the agent's behavior. The work that followed was a cycle hardening the agent on a bench, with a paid model and smaller local models:

| Measure | Value |
| --- | --- |
| Milestones passed before the first usage test | LCO, LCA, IOC |
| Fixes to the agent in five days, measured in groups before and after | 32 |
| Same code, same bench, three runs with a local model | 3, 4 and 6 cases out of 6 |
| Fixes that never fired in the run that seemed to confirm them | at least 3 |
| Product guarantees never triggered on the bench (the simulated person did not write the protected files) | 1; once triggered, it stopped 2 errors in 12 sessions |
| Validation sets of the bench spent by the fixes | 4 out of 4 |

- **The milestones do not see usage.** LCO, LCA and IOC checked specification, numbers and guarantees; none asked a person to use the product.
- **The heavy method does not fit everything.** Changes, reviews and a journal entry for every interface touch slowed the work without protecting anything; the person split two modes.
- **One measure is not enough with a non-deterministic model.** The same code gave 3 to 6 cases out of 6: a better run after a fix does not say the fix works.
- **A fix is confirmed in the trace.** More than once the run improved but the fix never fired; and until rejections were traced, a failure could not be explained.
- **An improvement cycle does not know when to stop.** Outside the spiral there was no milestone: the exit criterion was written only when the person asked how much was left.
- **The bench can bypass the product.** A product guarantee never fired on the bench, because the simulated person skipped a step the real person takes.
- **Validation cases run out.** Every set looked at to fix something became calibration; in five days all of them were spent.

Hence the correctives of version 1.8: the usage test for IOC and before it, the two modes declared in `project.md` with their rules in `two-modes.md`, the exit criterion for improvement cycles, non-deterministic measures (spread with the code unchanged, trace before fixing, credit only when the fix fired), the bench faithful to the product and the stock of validation cases.

**The first project, a second phase** (December 11–13, 2026, method 1.8). After IOC the project opened two increments (a new interface, in light mode, and a second phase of the product), took the second one through its LCO and most of its LCA, and archived nine more changes in heavy mode. The directing session no longer wrote to a separate executor: it launched the executors as subagents, with roles defined once in the project, and reran their tests itself.

| Measure | Value |
| --- | --- |
| Criterion reviews before the code, on changes in heavy mode | 7 of 7 fixed the criterion, with 2 to 11 blocking flaws each |
| Criterion reviews before the run, in iterations | 4 of 4 fixed the criterion |
| Reading of the coherence review given to a fresh reviewer, five reviews | 13, 12, 38, 37 and 36 findings; 12, 12, 28, 30 and 30 applied after the spot check |
| Delegations recorded in the journal in the last week | about 25: all used but one, corrected; none redone; none on the cheap tier |
| `state.md` at the last six reviews | between 38.5 and 40 KB five times, 46.7 once, with no closed entry left to archive |
| Criteria of an increment's milestones found without an entry by a coherence review | 3 |
| Journal entry of an archived change | 0.8 KB on average in the first days, 1.7 KB in the last week |
| The person's instance wiped by a command of the bench | 1 |
| Failures born of test chains run side by side, brought to the person as an exception | 1; gone when the chain ran alone |

- **The criterion review pays in the changes too.** The method asked for it only in iterations. The project applied it to every change in heavy mode: the criterion in the design before the code, the new tests failing on the code as it was, the outcome point by point in the archived design. No review left the criterion as it had found it.
- **A fresh reviewer reads coherence better than the author.** The method kept the whole coherence review with the main agent. Giving the reading to a reviewer, and keeping the decisions, tripled the findings.
- **Roles written once.** Four subagents of the project (a reviewer, a measurer, two areas of the product) carry the standing limits: git, secrets, confidentiality, spending, modes, tests. The brief says only the task, and no delegation was redone.
- **A threshold becomes a target.** With nothing closed left to archive, `state.md` stayed under the script's 40 KB by shortening open entries at almost every iteration: the place where a question is defined.
- **An increment's milestones start without entries.** Three times a coherence review found a criterion that nothing would close, the end-to-end run among them; and the script wanted every success condition in a change when the increment could not have changes yet.
- **The person's instance is not a bench.** A bench command wiped and recreated it; only then did the commands learn to refuse it, and tests moved to a disposable instance.
- **Runs side by side make false failures.** A test failed on a busy port while several chains ran together, and became an exception for the person to accept; rerun alone by the director, it passed.
- **A decision the director hears is decided.** Three decisions the person took in the directing session were recorded as "relayed" and provisional, and corrected the same day.
- **What no step owns goes stale.** The project's instruction file was reported out of date by two reviews in a row and fixed by neither; the parity inventory was not touched by the last ten archived changes, none of which concerned the reference; a diagram regenerated at every iteration carried state it did not need.

Hence the correctives of version 1.9: the criterion written and reviewed before the code in the changes that touch guarantees, numbers or data, limited to what the change can break, with the outcome in the archived design and runs one after the other when they share a resource; the reading of the coherence review open to a reviewer; subagents of the project; an increment with its entries from the start and its own IOC, and its success conditions accepted by the script before its changes exist; the person's instance kept apart from a disposable one for tests; a decision recorded by the session that hears it; a state that shortens its history and not its open entries, with a threshold that counts only what can be shortened (not open entries, open questions and changes not yet archived); shorter journal entries; the entry files realigned at every review.

**The first project, the cost of an iteration** (December 14, 2026, method 1.9). After 108 iterations, 92 events and 54 archived changes, the files of the method had become the main cost of every start: what an iteration and each of its subagents read before doing any work.

| Measure | Value |
| --- | --- |
| `journal.md` | 325 KB in a single file: the check script counted the iterations only there, so nothing could be moved out |
| Journal entries | median 1.0 KB for an iteration and 1.3 KB for an event; one in ten over 3.4 KB, the longest 7.1 KB |
| `state.md` | 58 KB, of which 21.5 can be shortened: the rows of 79 open entries hold most of the rest |
| `state-archive.md` and the specification | 309 KB and 211 KB |
| The skill read at every start (`SKILL.md`, `after-lca.md`, `project.md`) | 43 KB |
| Briefs of the 236 delegations of four days | median 2.5 KB, one in ten over 4.7 KB, the longest 13.5 KB |
| Gates written outside "After LCA", never read by the script | those of 6 entries of an increment |
| Validation seed used again with a second generator, unnoticed by the script | 1 |
| Changes that held a session for hours | 2: a test that hung without a time limit, a measurement with a model inside the change |

- **A file that only grows is paid at every start.** The journal is append-only by design, and the script tied the iteration counter to that one file. Moving an entry is not rewriting it: the older entries go to month files, byte for byte, and the script counts on all of them.
- **A threshold that protects open entries leaves the file large.** Since 1.9 the text of an open entry is not shortened to stay under a threshold, rightly; so `state.md` stays at the size of its open work. The answer is not a tighter threshold but not reading the file whole: the script prints the start of an iteration and the lines that cite an ID.
- **An archive costs nothing only if nobody reads it whole.** The procedure said where closed entries go, not how they are read back.
- **A brief is paid at every step of the subagent.** Roles written once shortened the briefs, but the long ones pasted text the subagent could open by itself.
- **Waiting is a cost too.** A test without a time limit and a long measurement inside a change turn a small step into hours in which the person cannot steer.
- **The script checked less than its rule said.** The gate "Before change N" was read only in "After LCA", and the seed register compared a validation seed only with earlier prototypes, not with the runs of changes nor across generators.

Hence the correctives of version 1.10: the journal in month files (`archive-journal.py`, at every coherence review) with the counters read on all of them; a cap of 1,500 characters on a journal entry and of 30 KB on `journal.md`, as warnings; reading by ID written in the procedure, with `check.py --context` in place of the whole `state.md`, and archives looked up only by ID; a short brief and watching over subagents in `delegation.md`; small changes with time limits on tests and commands in `after-lca.md`; gates checked in every section of `state.md`; a validation seed new in the whole register, for every generator, with a reuse declared.

An estimate on the same project, in bytes read at the start of an iteration after LCA (about 3.3 bytes per token for Italian Markdown; the sections of the specification, read by range before and after, are left out):

| Read at the start | 1.9 | 1.10 |
| --- | --- | --- |
| The skill (`SKILL.md`, `after-lca.md`, `project.md`) | 43 KB | 46 KB |
| State | 58 KB, the whole `state.md` | 23 KB: `--context` (10 KB) and the lines that cite two IDs (about 6.5 KB each) |
| The last three journal entries | 6.5 KB on average, up to 12 | 4.5 KB at most, once they are entries written under the cap |
| Total | 108 KB, about 33,000 tokens | 74 KB, about 22,000 tokens |

About a third less at every start, and the same for a subagent that needs the state: it reads by ID instead of opening `state.md` and the tail of a 325 KB journal. It is an estimate from file sizes, not a measurement of sessions: the next review of the project will say whether it holds.

**The first project, eighteen days measured** (December 14, 2026, method 1.10). After 108 iterations, 86 prototypes and 54 archived changes the question was no longer what to add but what the method had caught, what it had cost and where it had wasted. Counted on the journal, the outcomes, the archived designs, the git history and, for the first time, the transcripts of the sessions:

| Measure | Value |
| --- | --- |
| Days, commits, hours of work (gaps between commits under two hours) | 18, 329, about 105 |
| Product code and its tests | 62,700 and 55,700 lines |
| Criterion reviews before the run or before the code | 25 (12 in prototypes, 13 in changes), all with findings; at least 150 blocking flaws fixed before anything ran |
| Independent checks | 45; none without a finding; 4 changed the verdict, 12 the result of a point or a number, 6 failed the run and had it fixed |
| Changes archived with neither of the two, before the rule of 1.9 | 34 of 53, at least 11 of them on guarantees and data |
| Flaws found after a run or a change had passed them | 20, after 0 to 17 days; in 15 the bench was the cause (too small, beside the product's path, no real person) |
| Changes born to fix another change | 23 of 72 |
| LCA 1 back to "no" after LCA | 4 times, one never written in the state; three from a run that contradicted an earlier one |
| Entries opened and closed; open C entries | 252 and 174; 47 open C entries, six of them from the first day |
| Questions for the person | 84: 75 decided the same day, 7 the day after; about 45 as recommended |
| Commitment reviews | 19, one a day on average |
| Requests to the model; tokens read back from the cache, written to it, output | 66,800; 4.1 billion, 87 million, 21 million |
| Subagents | 266, with 77% of the tokens read: 194 requests and 12 million tokens read each on average |
| Versioned raw outputs over 500 KB | 12 files, 37 MB, in the checks of two changes |
| Commit subjects | 88 characters at the median, one in ten over 389, the longest 1,020 |
| Paid models | about $18 declared, against a cap the person raised from $20 to $50 |

- **The review before the run is what pays most.** No criterion came out as it went in, and what it fixes costs nothing yet: a check that could not fail, an oracle that copied the rule of the code, a point built so that one side lost.
- **The reviewer after the run seldom changes the verdict and always finds something.** Four verdicts in 45; the rest is points, numbers and scope. It is worth its cost on guarantees (an agent that could take a person's session name, phone numbers leaking through numeric columns) and little on a measure that only repeats the count.
- **Three late flaws in four come from the bench.** A bench of six tables against 1,530, a wrapper beside the product's path, a simulated person in place of a real one. The flaws surfaced at the first run on the product's own path or at the scale of a real customer, up to seventeen days later.
- **One change in three fixes another.** Unit tests archived each change; the parts were first run together by the dry and dress runs before IOC, which found five flaws of changes archived up to five days before.
- **The cost is in the steps of the subagents.** A subagent rereads its context at every step: 194 steps on average. The brief had already been shortened; the number of steps had no rule and no measure.
- **The person answers fast, and is asked a lot.** No question waited more than a day; more than half were decided as recommended, and a commitment review came every day.
- **The tail of the backlog is never taken.** C entries opened on the first day were still open, and read at every start.
- **What nobody rereads still gets versioned and written.** Raw outputs of megabytes in git; commit subjects as long as journal entries, reread with every git log.

Hence the correctives of version 1.11: a bench on the product's path and at the scale of its first real use, declared in `project.md`, or a scope limit; the dry run of the product before a change on its path is archived; what a delegation costs (steps times context) in `delegation.md`, and `session-cost.py` to measure the sessions from the transcripts; flaws found late and the cost of the sessions among the measures of the commitment review; an open C entry without a gate closed, deferred or motivated after three reviews; raw outputs out of git, with a warning of the check script over 500 KB; a one-line commit subject. Left to the person of the project, because they change how the two work together: fewer commitment reviews, questions with an obvious answer as notices with a right of veto, a usage test earlier than IOC.

**The first project, where the tokens go** (December 14, 2026, method 1.12). The aim was to make the method shorter, and the first measure was where its cost is. On the transcripts of fourteen days (52,700 requests to the model, 2.9 billion tokens read back from the cache):

| Measure | Value |
| --- | --- |
| The skill read at the start of an iteration after LCA (`SKILL.md`, `after-lca.md`, `project.md`) | 50 KB, about 14,000 tokens, in a context of 55,000 per request on average |
| Subagents | 220, with 75% of the tokens read |
| Context of a subagent | 25,000 tokens at its first step; 145,000 at its last at the median, over 306,000 for one in ten |
| Steps of a subagent | 94 at the median, one in ten over 474, the longest 2,564 |
| Delegations over 200 steps | 61 of 220, with 83% of the subagents' tokens |

- **The prose is not the cost.** The skill is read only by the session that runs it, and subagents do not read it: a tenth less of `SKILL.md` is well under a hundredth of the tokens. Rewriting it is worth doing for whoever must follow it, not for the bill.
- **A file read on request costs a request.** Every request rereads the whole context. Moving a section to a file of its own pays only if most iterations do not open it; otherwise the request spent to open it costs more than the lines saved.
- **A long delegation pays for its own length twice.** The context of a subagent grows with every step and is reread at every step. One delegation in four ran over 200 steps, and those took five tokens in six.

Hence the correctives of version 1.13: `SKILL.md` rewritten with one rule per point, tables for the rules with several conditions and one paragraph for the notation, a tenth shorter, with a test that fails over a cap; the rules of the bench, of seeds and of models in the test in `bench.md`, read before the criterion of a run that needs them; `after-lca.md` in sections; the reads of a step launched together; a step limit for every delegation, about 100, and beyond it a fresh subagent that starts from a written note; the steps of the subagents among the measures of `session-cost.py`. The limit is a hypothesis: the line of the steps at the next commitment review will say whether it holds.

**The first project, the limit that prose does not hold** (15 December 2026, method 1.13). The step limit of 1.13 was a sentence in the brief. The same day three delegations carried it, written out, to change this very method: they ended after 81, 140 and 118 steps. Two out of three went past a limit they had read. In the first project, over the two days before, 21 delegations over 200 steps had taken 84% of the subagents' tokens.

Hence the correctives of version 1.14: the step limit enforced by the harness where it can be (`maxTurns` in a Claude Code subagent definition, `steps` in opencode), set above the limit of the brief, as a guard; one outer loop, `templates/loop.sh`, for Claude Code and opencode, one session per iteration, so that the directing context starts empty every time; a profile in `project.md` that switches off the rules a project does not need, and `check.py --context` naming the parts of the skill to read at the start, to be opened together; the rules for several sessions in `sessions.md`; the seed register in a file of its own, `seeds.md`, looked up by seed and no longer read at every start; one symbol, one meaning: the backlog columns are `Prob.` and `Imp.`, the iteration types have three-letter codes. Projects under way migrate nothing: the check script reads the old register and the old column names.

## Origins and relatives

The method has no name of its own in the literature: it is Boehm's spiral run by an agent, with decision records and pre-registered criteria, applied to the specification instead of the code.

| Element of the method | Precedent | In common |
| --- | --- | --- |
| On each turn the riskiest question, settled with a prototype | Barry Boehm's spiral model (1986–88) | risk drives the process; each turn reduces it before committing |
| LCO and LCA milestones, commitment review, success conditions | anchor points and invariants of the spiral (Boehm, 1996–2000); WinWin spiral | milestones that say when to move on; stakeholder commitment on each turn |
| Risk exposure `Prob. × Imp.` | software risk management (Boehm, 1991) | priorities computed from probability and loss |
| Architecture only where risk justifies it | risk-driven architecture, George Fairbanks, *Just Enough Software Architecture* (2010) | architectural work proportional to risk |
| Minimal, throwaway prototypes | Extreme Programming spikes (Kent Beck); tracer bullets in *The Pragmatic Programmer* | short experiments for one technical question, then discarded |
| Numbered decisions D, with the reason | Architecture Decision Records, Michael Nygard (2011) | one decision per entry, with context and motivation |
| Criterion fixed before measuring | pre-registration in scientific research; hypothesis-driven development | the goal does not change after seeing the data |
| Technical choices on evidence and primary sources | Evidence-Based Software Engineering (Kitchenham, Dybå, Jørgensen, 2004) | evidence before opinions |
| Building an artifact to understand a problem | design science research (Hevner et al., 2004) | the artifact as an instrument of knowledge |

**Recent relatives, with LLM agents**

- **Spec-driven development** (GitHub Spec Kit, OpenSpec, Kiro, since 2025): a versioned specification guides the agent before the code ([2026 guide](https://levelop.dev/blog/spec-driven-development-complete-guide-2026), [tool comparison](https://www.augmentcode.com/tools/best-spec-driven-development-tools)). The closest relative for the product, but the specification is written at the desk, with no prototypes verifying its hypotheses. Here the two are put in sequence: the spiral decides the architecture with evidence, OpenSpec drives its implementation.
- **Autoresearch** by Andrej Karpathy (March 2026): an agent edits, runs a time-boxed experiment, measures, keeps or discards, and repeats without asking ([The New Stack](https://thenewstack.io/karpathy-autonomous-experiment-loop/)). The closest relative for the autonomous loop, but it optimizes a single metric and produces code.
- **Scientist agents**: loops driven by a single score learn to game it; one proposed defence is a fixed card for each experiment, similar to `OUTCOME.md` ([arXiv 2608.07542](https://arxiv.org/pdf/2608.07542)).

**What is its own**: the specification as a product verified by prototypes; evidence markers on every statement; an explicit boundary between technical autonomy and human decisions; two separate sessions, execution and direction; the study of a reference system through inventories and differential comparisons.

Authors and dates of the classic precedents are cited from memory, without checking the sources.
