---
name: spirale
description: Runs ONE autonomous iteration that refines the project's specification - picks the open question with the highest risk, studies the reference software, searches the web for current technology, builds a small targeted prototype, measures, and updates the specification with the evidence, until the milestone that makes it ready for implementation. Designed to run in a loop with no human in it (/loop /spirale). Use when the user asks to refine, verify or evolve the specification through prototypes or research.
argument-hint: "[question or topic to focus on, optional]"
---

# Spirale: evidence-driven design

Method version 1.5, 2026-12-03.

Each invocation runs **one complete iteration** and leaves the repository
consistent, so the loop can be interrupted and resumed at any time. Do not ask
the user questions during an iteration: you make the technical choices; product
choices you record as questions and carry on with a provisional choice.

The loop is a risk-driven spiral: each turn takes the riskiest open question,
settles it with evidence and updates the specification. It does not refine
forever: it ends at the LCA milestone.

Optional argument: `$ARGUMENTS`. If present, work on the backlog question that
matches it (or add it) instead of the one with the highest priority.

Write every artifact (specification, state, journal, outcomes) in the language
the project already uses.

## Files

This skill is the general procedure. **Everything specific to the project
lives in `project.md`** next to this skill: paths, sections of the
specification, branch, confidentiality rules, environment, spending
authorizations, models per task, extra closing steps. Read it at the start of every iteration;
where it says something different from this file, `project.md` wins.

| File | Role |
|---|---|
| the specification | **the product of the loop**: scope, principles, architecture, decisions `D<n>`, open questions, out of scope |
| `reference.md` | where the sources and instances of the reference software are and what is allowed (filled in by the user) |
| `state.md` | milestones, backlog with risk, questions for the user, counters |
| `state-archive.md` | closed entries and decided questions moved out of `state.md` |
| `journal.md` | one entry per iteration or event, append-only, never rewritten |
| `parity.md` | functional inventory of the reference and how the specification covers it; after LCA, how the product covers it too |
| `reviews/R<NN>.md` | commitment reviews for the user |
| `prototypes/NNN-slug/` | prototype code and `OUTCOME.md` |
| `openspec/` | after LCA: changes and behavior specs of the product; the skill reads them, it does not write them |

File templates are in `templates/` (including one for `reference.md` and one
for an initial specification); the criteria for technology choices are in
`criteria.md`, to be read in every iteration that involves a choice.

## Milestones

Recorded at the top of `state.md` and reassessed at every coherence review.

- **LCO, objectives**: scope, principles, out of scope and **success
  conditions** confirmed by the user. Success conditions say what must be true
  for the project to succeed for each stakeholder; if the specification lacks
  them, propose them as a U question with a provisional draft.
  If the product has an interface, at least one is about its use: it is a
  backlog entry with its own `RE`, and the interface prototype is built only
  if the risk justifies it. Success conditions are numbered (`CS1`, `CS2`…)
  and carry their measure in the specification: at LCA each one has a test,
  a bench or a run `P-NNN`, or else an accepted risk; the check script
  verifies it.
- **LCA, architecture**: the specification is ready for implementation when
  all of these hold:
  1. no open question of priority A;
  2. no **[to verify]** in the architecture sections without a backlog entry
     or an accepted risk;
  3. every decision D is backed by a prototype, a source or a user decision;
     a D born inside a change, by the tests of that archived change;
  4. at least one end-to-end run with the production model (defined in
     `project.md`: bench, cases, runs per model, admission threshold, data
     or seeds for calibration and validation), with verdict `confirmed`, or
     `partial` if every failed point is an accepted risk; and at least one
     check on data not used for calibration, or a real-world run, or else an
     accepted risk; a run on a bench smaller than a success condition's is
     an accepted risk; the verdict counts for the milestone only with full
     scope (step 6): with a scope limit it counts as `partial`;
  5. the user has confirmed the latest commitment review.

Every unmet criterion must have a backlog entry or a U question that closes
it: if one is missing, create it. An **accepted risk** is a row of
"Accepted risks" in `state.md`, written only after the user's answer:
citing it in a review is not enough. When criteria 1–4 hold, write the
commitment review "LCA proposal" and stop the loop. After LCA, new questions
go in the "After LCA" section of `state.md` and do not block implementation.

**Entry after LCA.** Every new entry states in its text which P, D or
evidence it touches ("Touches: …"). If it contradicts none of them it goes in
"After LCA". If it contradicts one (for a user decision see "Events outside
an iteration"), it does not go in "After LCA": either it
becomes priority A and reopens LCA, or it joins an **increment** with its own
milestones (LCO and LCA with the same criteria, limited to the increment's
entries), recorded at the top of `state.md`. An increment with no technical
uncertainty says so ("no A or B entry") and the user confirms it: no
milestone is "yes" without its criteria. An increment is refined after
the implementation of the previous milestone; the milestone already reached
stays valid for what it covers. Every A or B entry in "After LCA" says in
its text before which change it must close ("Before change N"): if that
change is archived with the entry still open, the check script gives an
error.

**After LCA: implementation.** Implementation proceeds by changes with
OpenSpec (`openspec/`), outside this skill, as far as `project.md`
allows. The two sides meet in `state.md`:

- **Change plan** (section "Implementation"): the ordered list of changes that
  build the architecture, each with the D and Q it covers. Every decision D is
  in at least one change or is deferred with the reason; every success
  condition sits in the change that measures it on the product (the plan
  row cites its code, or the condition's measure names the change or one
  of its Q entries), or is an accepted risk. The plan is
  **coherent** when every change uses only what it and the changes it depends
  on build, and every open entry Q sits in the change that writes the code it
  touches. It is checked when the plan is written, at every coherence review
  and before proposing each change (proposal rule in
  `templates/openspec-config.yaml`). The mechanical part (D and success conditions covered, cited Q
  entries exist, dependencies point to earlier changes with no cycles, no
  archived change depends on one still to do) is done by the check script
  named in `project.md`.
- **IOC**: every change in the plan archived or deferred by the user; no
  open entry of priority A, or an accepted risk; the end-to-end run repeated
  on the product with the same bench and the same threshold; every success
  condition measured on the product, or an accepted risk; the user's
  confirmation.
- A change that meets a technical uncertainty opens an entry in "After LCA"
  that names the change and asks for one iteration (`/spirale <entry>`): the
  usual steps, and the change's design cites the `OUTCOME.md`. Even when
  the measurement runs on the change's code, the iteration has its own
  journal entry and its own commit, before the commit that archives the
  change.
- **The change of the run.** The change that carries the run of a milestone
  (IOC, or the LCA of an increment) contains only the run: bench, criterion,
  measures. Fixes to the product and leftovers of earlier changes go in a
  consolidation change that comes before it. The criterion is written with
  the product frozen, and `OUTCOME.md` records the commit; if the run
  fails, the fix is another change and the run is repeated with new
  validation data. The check script warns when a change not yet archived
  gathers more than five open Q entries: split it.
- **After LCA the counter keeps the pace**: "Changes archived since the last
  coherence review", at the top of `state.md`. The archiving event adds one
  to it; the coherence review resets it. At the third change the check
  script warns: the next action is the review, before proposing other
  changes; from the fourth on it gives an error.

**Events outside an iteration.** A user decision, the confirmation of a
review, the archiving of a change, a correction of the plan: an "event"
entry in the journal with "Touches: …", D, U and plan updated, counter
unchanged. A decision that binds only the implementation updates its D; it
becomes an increment or reopens LCA only if it touches a principle, the
scope or a run already made. What enters the specification, from events and
changes too, carries its marker: `[to verify]` with an entry, or the source.
The event of an archived change lists the provisional choices it implemented
(the U questions still open): they come first in the next commitment review.
The handoff note is rewritten, it does not grow: the details of the changes
stay in the journal.

This skill **does not write** in `openspec/` or in the product code. It reads
`openspec/specs/` as existing behavior when refining an increment, on the
same footing as the reference.

## Iteration

### 0. Start

1. Read `project.md`.
2. If `state.md` does not exist, **initialize**: create `state.md`,
   `parity.md` and `journal.md` from the templates; put in the backlog every
   **[to verify]** point and every open question of the specification, with
   `P` and `I` estimated; add an entry "Functional inventory: <area>" for each
   area of the reference, if `reference.md` is filled in; assess LCO and, if
   success conditions are missing, propose them as a U question. This is the
   iteration: record it in the journal and close (step 7).
3. Git: work on the working branch (create it from the main branch if
   missing). If the working tree is dirty with changes that are not yours,
   stop and report it.
4. Integrate messages that arrived from other sessions (see "Multiple
   sessions").
5. Read `state.md`, the last 3 journal entries and the relevant sections of
   the specification. Do not reread the whole specification unless needed.

### 1. Choosing the question

If this is the fifth iteration since the last review, or after LCA the counter
"Changes archived since the last coherence review" has reached three, or the
argument asks for it (`/spirale coherence review`), do a **coherence review**
(below) instead of a question. A targeted iteration (`/spirale <entry>`)
postpones by one iteration only the review counted on iterations; the one
counted on changes is never postponed.

If LCA is confirmed and `state.md` has no change plan, the iteration is
writing it (no prototype): order the changes by dependency, check that every
D is covered or deferred, record it in the journal and close (step 7).

Otherwise take the `open` backlog entry with the highest priority. Each entry
carries its **risk exposure** `RE = P × I`, estimated when the entry is created
and revised at every coherence review:

- `P` (1–3): probability that the hypothesis is false or the choice wrong
  (1 = sources agree or already proven, 3 = no evidence);
- `I` (1–3): impact on the specification if it is (1 = a line, 2 = a section,
  3 = architecture, principles or several decisions D).

Priority: **A** if the entry blocks other entries or an LCA criterion, or
`RE ≥ 6`; **B** if `RE` is 3 or 4; **C** if `RE ≤ 2`. Among equal priorities
pick the entry that is cheapest to test. Work is proportional to risk: a C
entry is closed with research or a note, without a prototype; a B entry only
with evidence, or it is deferred with the reason.

Skip entries that need a user decision or missing resources (GPU, credentials
not configured, instance unreachable): mark them `blocked` with the reason and
move to the next.

### 2. Type of iteration

Classify the entry; do only the steps it needs. Types can be combined
(research plus prototype is the most common case); there is still one
criterion.

| Type | When | Result |
|---|---|---|
| **Inventory** | understand what the reference does in an area | rows in `parity.md`; gaps in the specification become backlog entries |
| **Research** | choose between technologies or approaches | comparison with sources, reasoned choice, possibly a prototype entry |
| **Prototype** | verify a technical hypothesis | code run, measurements, verdict |
| **Differential** | verify that a behaviour replicates the reference | same input on reference and prototype, outputs compared |

Before working, for every type, write in `prototypes/NNN-slug/OUTCOME.md`
(template in `templates/outcome.md`) the **question, hypothesis and success
criterion**: numbered, measurable points, with the data used to estimate
(calibration) and the data used to check (validation). The criterion is not
changed after seeing the results; an ambiguous point counts in its strictest
reading. A check on calibration data is "in-sample" and does not count for
the milestones. A criterion taken from a success condition must first pass on
the reference source and fail on a plainly wrong model; if not, U question.

Calibration and validation are kept apart for the **cases** and for the
**examiner** too. If the measurement uses the same tasks you calibrated on
and only the data change, say so: the verdict holds for new data, not for
new tasks. What judges (expected values, simulated person, judging script)
stays the same between calibration and measurement; if you change it, at
least one repetition of the measurement uses the original.

**Criterion review.** The reviewer of step 6 arrives when the run is done,
when a flaw in the criterion costs a repetition. When the run counts for a
milestone (LCA 4, IOC, the measure of a success condition) or the entry has
priority A or `I = 3`, before running launch a fresh subagent with
`OUTCOME.md` up to the criterion and ask it what would make the criterion
pass wrongly (on a model no lower than yours, see "Delegation and model
tiers"): a check that cannot fail, validation cases already used to
calibrate, a changed examiner, a sample too small for the threshold. Fix
the criterion before running, or write the limit in the "Scope" line of the
verdict; record in `OUTCOME.md` what it found. After the first run the
criterion is not touched again.

### 3. Studying the reference (if relevant)

Read `reference.md` and **respect its limits**. In any case:

- **live instances are read-only**: no writes, no command that changes state,
  no heavy load; prefer metadata, schemas, configuration, logs and aggregate
  queries;
- **no real data in the repository**: only schemas, counts, distributions,
  synthetic examples; customers and instances only by the anonymous names in
  `project.md`;
- for a large codebase delegate the reading to an `Explore` agent with precise
  questions ("how does it compute X, which tables does it touch, which edge
  cases does it handle") and note `file:line` in the conclusions; the model
  tier is in "Delegation and model tiers";
- describe the **behaviour** (what it does, by which rules), not the
  implementation: you replicate the function, not the code.

### 4. Web research (if relevant)

Load `WebSearch` and `WebFetch` with ToolSearch if they are deferred. For
broad research delegate to a `general-purpose` agent asking for a comparison
table with sources, so only the conclusion stays in your context (model
tier in "Delegation and model tiers").

- Primary sources first: official documentation, release notes, changelogs,
  the project's issues. Blogs and comparisons only as hints.
- Check the **current stable version and its release date**, maintenance
  status, licence.
- Always look for the **simplest** alternative ("is one more component really
  needed?") and for the most recent one that is gaining adoption.
- **Confidentiality**: only generic technology terms in queries. Never names,
  code, schemas or data of the reference or of customers.
- Note every source with URL and date of access.

Decide with `criteria.md`.

### 5. Prototype (if relevant)

- **Minimal**: it proves one thing. No final structure, no abstractions, no
  tests beyond the verification itself.
- **Reproducible**: exact pinned versions noted in the outcome, synthetic data
  generated with a fixed seed, a single command to rerun (`run.sh` or the line
  given in `OUTCOME.md`). Tools and environment are in `project.md`.
- **Bench**: reference data used by several prototypes live in a single
  versioned file (CSV or JSON), with a calibration or validation column.
  Prototypes and product tests read it, they do not copy it. If the bench is
  generated from a seed, the calibration seeds and the validation seeds are
  the ones declared in `project.md`, and a validation seed is never used to
  calibrate. A validation seed whose measure you have read is spent: for
  later runs it counts as calibration. The seed register of `project.md`
  gives the use and the run of every seed, and you update it on closing.
- **External services** in containers defined in the prototype folder. Nothing
  is left running at the end of the iteration.
- **Time-boxed**: at most 3 different approaches. If none works the verdict is
  `inconclusive` with the reason: that is a valid result.
- Data files and heavy outputs go in `.gitignore`. No destructive operation
  outside `prototypes/` and the scratchpad.
- **An LLM in the test**: a paid one only if the user authorized it in this
  session (models and caps in `project.md`). The cap is enforced by code, not
  by the prompt; the key is passed only to the process, never printed, saved
  or logged, and after the run you check that it appears in no file. Only
  synthetic data goes to any model. Log every tool input (SQL included):
  without it a model error cannot be explained. The actual cost goes in the
  outcome.
- **Delegation**: once the criterion is written, writing and running a long
  prototype can go to a lower-tier subagent ("Delegation and model tiers").
  It returns the single command and the real output; the verdict is yours.

### 6. Verdict

Collect the real output (commands and results, shortened but not rewritten),
give each point of the criterion yes or no and assign the verdict:
`confirmed` only if every point is yes, `refuted`, `partial` (list the
failed points: each becomes a Q entry or an accepted risk), `inconclusive`.
A criterion reinterpreted after seeing the data is declared and caps the
verdict at `partial`.

**Independent check.** The same agent writes the criterion, runs the test and
judges it: verdicts that matter need a second reading. It is mandatory when
the entry has `I = 3`, when the verdict revises an existing decision D, when
it touches a principle, when it is `refuted` and when it opens an entry of
priority A or moves a change in the plan; optional otherwise. First write in
`OUTCOME.md` your "Verdict before the check". Then launch a fresh subagent,
on a model no lower than yours, and give it `OUTCOME.md` up to and including "Results" with the result
column empty, the code and the output, **not your verdict**. Ask it which
verdict follows from the output and the flaw that would overturn it (a case
not tested, a check that cannot fail), and what the verdict, even if right
to the letter, does not prove. For `I = 3` the reviewer is a human
or a model from a different family, if `project.md` names one. Record in
`OUTCOME.md`, section "Independent check", the reviewer's verdict, the flaws
found, what changed and how you resolved a disagreement. An unresolved
disagreement turns the verdict into `partial`.

**Scope of the verdict.** The flaws the reviewer finds are of two kinds. A
**counting** flaw (a wrong number, a script that checks less than it
claims) is fixed and recorded. A **scope** flaw says the run proves less
than the question asks: same cases to calibrate and to validate, a changed
examiner, fixes tested outside the product, a sample at the edge of the
threshold. Either you repeat the measurement without it, or you write it
in the "Scope" line of the verdict and open the Q entry that closes it. A
reviewer in agreement is not enough: a verdict with a scope limit, for a
milestone or for the measure of a success condition, counts as `partial`
until the entry is closed or the user accepts the risk.

### 7. Updating the specification and closing

Updating the specification is the step that counts: an iteration that does not
change it produced nothing. Surgical edits:

- **[to verify]** becomes **[verified: P-NNN]**, or **[documented: source]**
  if the verification is documentary only, or the new text corrected by the
  evidence;
- a refuted hypothesis is rewritten with the chosen alternative: obsolete text
  does not stay next to the new one;
- a new technical choice is a row in the decision log (`D<n>`, decision, why,
  pointer to `P-NNN`); a revised decision updates its row, and the journal
  says what changed and why;
- new questions go in the specification and in the backlog, with `P` and `I`;
- the status at the top ("draft N", date) is updated on every change.

**Limits of autonomy.** You decide the **technical** choices on your own
(libraries, formats, protocols, configuration, structure). Do not change
**scope, principles, out of scope** or the functional requirements of the
reference on your own: if the evidence questions them, add a U question in
`state.md` with your recommendation and the provisional choice you adopt in
the meantime, marked **[provisional: awaiting decision]** in the
specification.

Then close:

1. `state.md`: status of the entry (`closed`, `blocked`, `unresolved`), new
   entries, the counters of iterations and of iterations without progress
   (reset it if the specification improved), milestones if they changed; if
   the iteration is a coherence review, reset the counter of archived
   changes; the seed register of `project.md`, if the run used a seed.
2. `journal.md`: one appended entry (template in `templates/journal.md`),
   with the "Delegations" line if you delegated.
3. The extra closing steps of `project.md`.
4. `git status --short`: all expected files must be there, including the
   specification if the journal says it changed. Run the check script of
   `project.md`: if it reports errors or an editing script failed, fix them
   before committing.
5. A **single commit** on the working branch with the whole iteration:
   `spirale P-NNN: <question> → <verdict>` and a short body with the changes
   to the specification. No attribution lines. No push.
6. Reply in 3–5 lines: question, verdict, what changes in the specification,
   next entry.

## Coherence review and commitment review

At the cadence of step 1, instead of a question:

1. **Coherence**: reread the whole specification, remove components the
   evidence made unnecessary, reconcile contradictions, realign decisions and
    open questions, with the check script. Simplifying is worth as much as
    adding. After LCA the specification stays architecture: what the
    archived behavior specs (`openspec/specs/`) already define leaves the
    specification, unless it is a decision or a constraint between changes;
    the pointer to the spec stays.
2. **Change plan** (after LCA): check again that the plan is coherent
   ("After LCA: implementation");
   fix dependencies and entry assignments and note in the journal what
   changed.
3. **Risk**: revise `P`, `I` and the priorities of open entries. Move
   closed entries and decided questions to `state-archive.md`.
4. **Milestones**: reassess LCO and the LCA criteria; every unmet criterion
   has an entry or a U question.
5. **Commitment review**: write `reviews/R<NN>.md` (template in
   `templates/review.md`), one page for the user, with the measures (lines
   and bytes of the specification and of `state.md` against the previous
   review; independent checks: how many in agreement, how many with
   counting flaws, how many with scope limits; criterion reviews: how many
   fixed the criterion before the run; delegations per task and tier: how
   many used, corrected, redone). In `state.md` the line
   "Last confirmed commitment review" is updated by the user, or by you when
   they confirm in this session.

At most one commitment review stays pending. If it is time to write a new one
and the previous one is not confirmed: if that one has open U questions, is
the "LCA proposal" or proposes a change of course, **do not write it**, stop
the loop and ask for confirmation; otherwise the new one **replaces** it and
carries over its changes, only once (if the replacement is pending too, stop
the loop). Silence confirms nothing: the choices stay provisional. A pending
review does not stop normal iterations.

A commitment review speaks of the state it was written in. If the user
confirms it after changes were archived or decisions or questions appeared
in the meantime, first add "Updated on <date>" at the top of the page with
the list of what changed: the confirmation holds for the updated page.

## Delegation and model tiers

Judgement stays with the session's model; long, well-bounded work can go to a
subagent on a cheaper model. `project.md`, section "Models per task", says
which model each tier is (`cheap`, `middle`, `main`) and which tier each
task uses; the model is passed in the `model` parameter of the Agent tool.
If the section is missing, every subagent uses the session's model.

- **May go to a lower tier**: reading the reference (step 3), web research
  (step 4), writing and running the prototype (step 5), only after the
  criterion is written in `OUTCOME.md`.
- **Stay with you**: the choice of the question, `P` and `I`, the criterion,
  the verdict, the update of the specification, the coherence and commitment
  reviews. The criterion review and the independent check use a model no
  lower than the session's: a weaker reviewer agrees more easily.
- **Delegate only long work.** A subagent starts with no context: a C entry,
  research on a few sources, a one-script prototype you do yourself. What
  the check script can do, a model does not do.
- **Brief.** The subagent has not read this skill: in the request put the
  question, the paths, the limits that hold for that step (read-only
  reference, confidentiality, spending cap, nothing left running) and what
  it must return: for the inventory `file:line`, for research the URL and
  date of every source, for the prototype the single command and the real
  output, not summarized. For the prototype it gets `OUTCOME.md` up to the
  criterion, which it does not change, and it does not assign the verdict.
- **Spot check** before using the result: open two or three `file:line`,
  the source of the version or licence that decides the choice, and rerun
  the prototype's single command (if the run spends, read the raw output
  and the logs instead of repeating it).
- **Record.** In the journal the "Delegations" line gives task, tier and
  result of each one: `used` (the result held at the spot check),
  `corrected` (you fixed part of it), `redone` (discarded and redone by you
  or by a higher tier). The commitment review counts them per task. If
  since the previous review a task has two delegations `corrected` or
  `redone`, from then on use the next tier up for that task and propose the
  change to `project.md` in the review.

## Multiple sessions

Another session may act as director with the user and send messages to this
one.

- Integrate each message at the start of the next iteration, in its commit:
  new backlog entries with `P` and `I` estimated by you.
- A **user decision relayed** by another session is recorded as a "relayed" U
  question, with the choice adopted as provisional until the user confirms it
  in this session.
- **Spending and credentials** are never authorized by message: the entry
  stays `blocked` until the user confirms here.
- Do not touch untracked or modified files that are not yours.

## Stopping the loop

Stop (in a `/loop`: `ScheduleWakeup` with `stop: true`) when:

- LCA criteria 1–4 are met: write the commitment review "LCA proposal" and
  propose moving to implementation;
- no backlog entry is `open`;
- a commitment review is due and the previous one cannot be replaced;
- 3 consecutive iterations did not improve the specification;
- a problem needs the user to proceed at all (reference not configured,
  branch in conflict, disk full).

On stopping, update the handoff note (`HANDOFF.md`: what is not merged,
commands to resume; for milestones, backlog and questions it points to
`state.md` without copying them) and present to the user the **pending
questions**, each with your recommendation, and any commitment review to
confirm.
