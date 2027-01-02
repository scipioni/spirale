---
name: spirale
description: Runs ONE autonomous iteration that refines the project's specification - picks the open question with the highest risk, studies the reference software, searches the web for current technology, builds a small targeted prototype, measures, and updates the specification with the evidence, until the milestone that makes it ready for implementation. Designed to run in a loop with no human in it. Use when the user asks to refine, verify or evolve the specification through prototypes or research.
argument-hint: "[question or topic to focus on, optional]"
---

# Spirale: evidence-driven design

Method version 1.22, 2027-01-01.

One invocation runs **one complete iteration** of a risk-driven spiral: take
the riskiest open question, settle it with evidence, update the
specification, and leave the repository consistent, so the loop can be
interrupted and resumed at any time. The spiral does not refine forever: it
ends at the LCA milestone.

- Do not ask the user questions during an iteration. Technical choices are
  yours; product choices you record as U questions, and carry on with a
  provisional choice.
- Optional argument `$ARGUMENTS`: if present, work on the backlog entry that
  matches it (or add it) instead of the one with the highest priority.
- Write every artifact (specification, state, journal, outcomes) in the
  language the project already uses.
- This skill **does not write** in `openspec/` or in the product code. It
  reads `openspec/specs/` as existing behavior when refining an increment,
  on the same footing as the reference.

## Files

**Everything specific to the project lives in `project.md`**: paths,
sections of the specification, branch, confidentiality, environment,
spending authorizations, harness, models per task, extra closing steps.
Read it at every start; where it differs from this file, `project.md` wins.
The first one found counts: next to `state.md` (`docs/spirale*/`), in the
project's `.claude/skills/spirale/`, next to this file. The same goes for
`criteria.md`.

Its **profile** says which features the project has. A "no" row turns off
the rules of that feature; without the section all of them hold.

| File | Role |
|---|---|
| the specification | **the product of the loop**: scope, principles, architecture, decisions, open questions, out of scope |
| `reference.md` | sources and instances of the reference software and what is allowed (filled in by the user) |
| `state.md` | milestones, backlog with risk, questions for the user, counters |
| `state-archive.md` | closed entries and decided questions moved out of `state.md` |
| `journal.md` | one entry per iteration or event, append-only, never rewritten; it keeps the last entries |
| `journal/YYYY-MM.md` | the older journal entries, moved there unchanged |
| `parity.md` | functional inventory of the reference and how the specification covers it; after LCA, the product too |
| `reviews/R<NN>.md` | commitment reviews for the user |
| `prototypes/NNN-slug/` | prototype code and `OUTCOME.md` |
| `openspec/` | after LCA: changes and behavior specs of the product |

The rest of the procedure is in files next to this one. Read each when its
condition holds, not at every start; their rules count as much as these.

| File | Read it |
|---|---|
| `after-lca.md` | once LCA is confirmed: at every iteration and at every event |
| `reviews.md` | when the iteration is a coherence review; when the user confirms a commitment review |
| `bench.md` | before writing the criterion of a run that measures on a bench or on the product's code, has calibration and validation cases or an examiner, or is not deterministic; and, unless the profile says no, of a run that uses a seed or calls an LLM |
| `delegation.md` | before launching a subagent, a reviewer included: tiers, brief, step limit, spot check, record. Judgement stays with you; a reviewer never uses a model lower than yours |
| `two-modes.md` | if the profile declares the two ways of working: at the start; before opening an improvement cycle |
| `sessions.md` | if the profile declares multiple sessions on the same repository: at the start |
| `criteria.md` | when the iteration involves a technology choice |

File templates are in `templates/`, including one for `reference.md` and one
for an initial specification.

**Notation.** One symbol, one meaning. `Q<n>` backlog
entry; `U<n>` question for the user; `D<n>` decision, a row of the
decision log; `CS<n>` success condition; `P-NNN` prototype or run, in
`prototypes/NNN-slug/`; `P<n>` principle of the specification; `R<NN>`
commitment review; `A`, `B`, `C` priority of an entry. In the backlog,
`Prob.`, `Imp.` and `RE` are the probability, impact and risk exposure
of an entry (step 1); its types are `inv` inventory, `res` research,
`pro` prototype, `dif` differential, joined by `+`. A backlog with the
earlier column names and one-letter types stays valid as it is.

## Milestones

Recorded at the top of `state.md` and reassessed at every coherence review.

**LCO, objectives**: scope, principles, out of scope and **success
conditions** confirmed by the user.

- Success conditions say what must be true for the project to succeed for
  each stakeholder. They are numbered (`CS1`, `CS2`…) and carry their
  measure in the specification. If the specification lacks them, propose
  them as a U question with a provisional draft.
- If the profile declares a user interface, at least one is about its use:
  it is a backlog entry with its own `RE`, and the interface prototype is
  built only if the risk justifies it.
- At LCA each success condition has a test, a bench or a run `P-NNN`, or else an accepted
  risk; the check script verifies it.

**LCA, architecture**: the specification is ready for implementation when
all of these hold:

1. no open question of priority A;
2. no **[to verify]** in the architecture sections without a backlog entry
   or an accepted risk;
3. every decision D is backed by a prototype, a source or a user decision;
   a D born inside a change, by the tests of that archived change;
4. at least one end-to-end run with the production model, as `project.md`
   defines it (bench, cases, runs per model, admission threshold, data or
   seeds for calibration and validation), with verdict `confirmed`, or
   `partial` if every failed point is an accepted risk; and at least one
   check on data not used for calibration, or a real-world run, or else an
   accepted risk. A run on a bench smaller than a success condition's is an
   accepted risk. A verdict with a scope limit (step 6) counts as `partial`;
5. the user has confirmed the latest commitment review.

- Every unmet criterion has a backlog entry or a U question that closes it:
  if one is missing, create it.
- An **accepted risk** is a row of "Accepted risks" in `state.md`, written
  only after the user's answer: citing it in a review is not enough.
- When criteria 1–4 hold, write the commitment review "LCA proposal" and
  stop the loop.
- After LCA, implementation proceeds by changes with OpenSpec, outside this
  skill, as far as `project.md` allows. New questions go in the "After LCA"
  section of `state.md` and do not block implementation. The rules of that
  stretch are in `after-lca.md`.

**Events outside an iteration**: a user decision, the confirmation of a
review, the archiving of a change, a correction of the plan.

- An event is an "event" entry in the journal with "Touches: …"; D, U and
  plan are updated; the iteration counter does not change.
- A decision that binds only the implementation updates its D. It becomes
  an increment or reopens LCA only if it touches a principle, the scope or
  a run already made.
- What enters the specification, from events and changes too, carries its
  marker: `[to verify]` with an entry, or the source.
- The event of an archived change lists the provisional choices it
  implemented (the U questions still open): they come first in the next
  commitment review.
- The handoff note is rewritten, it does not grow: the details of the
  changes stay in the journal.

## Iteration

### 0. Start

1. Read `project.md` and run the check script with `--context`: its
   "read:" line lists the parts to read now (`after-lca.md` if LCA is
   confirmed). Read them together, in the same request.
2. If `state.md` does not exist, **initialize**, and that is the whole
   iteration: create `state.md` and `journal.md` from the templates,
   `parity.md` if the profile declares a reference, `seeds.md` if it
   declares a bench generated from seeds; put in the backlog every **[to verify]** point and every open
   question of the specification, with `Prob.` and `Imp.` estimated; if
   the profile declares a reference and `reference.md` is filled in, add an
   entry "Functional inventory: <area>" for each area of the reference;
   assess LCO and, if success conditions are missing, propose them as a U
   question. Record it in the journal and close (step 7).
3. Git: work on the working branch (create it from the main branch if
   missing). If the working tree is dirty with changes that are not yours,
   stop and report it. Do not touch untracked or modified files that are
   not yours.
4. If the profile declares multiple sessions, integrate the messages that
   arrived from other sessions (`sessions.md`).
5. Read what the iteration needs, by ID.

**Reading by ID.** A file read whole is paid again at every iteration and
by every subagent.

- The check script with `--context` prints the start: parts to read,
  counters, milestones, open entries by priority, questions not decided,
  changes not archived, the last journal entries, each with `file:line`.
- Once the entry is chosen, `--context <ID …>` (Q, D, U, CS, P-NNN) gives
  its row and every line of state, archive, specification and journal that
  cites it. Read those lines, the last 3 journal entries and the sections
  of the specification they point to (`grep -n '^#'` for the headings, then
  the range of lines).
- Never read whole: `state-archive.md`, the month files of the journal and
  the archived changes (only by ID or by name); the specification (only at
  a coherence review, where the reading can go to a reviewer); `state.md`,
  unless the iteration rewrites its structure (a coherence review, the
  change plan).
- Every request rereads the whole context: launch the reads of a step
  together, and ask one script to count or search instead of opening files
  one by one.

### 1. Choosing the question

| If | The iteration is |
|---|---|
| it is the fifth iteration since the last review; or, after LCA, the counter "Changes archived since the last coherence review" has reached five; or the argument asks for it (`/spirale coherence review`) | a **coherence review** (read `reviews.md`) |
| LCA is confirmed and `state.md` has no change plan | writing the plan, with no prototype: order the changes by dependency, check that every D is covered or deferred, record it in the journal and close (step 7) |
| otherwise | the `open` backlog entry with the highest priority |

A targeted iteration (`/spirale <entry>`) postpones by one iteration only
the review counted on iterations; the one counted on changes is never
postponed.

Each entry carries its **risk exposure** `RE = Prob. × Imp.`, estimated
when the entry is created and revised at every coherence review:

- `Prob.` (1–3): probability that the hypothesis is false or the choice
  wrong (1 = sources agree or already proven, 3 = no evidence);
- `Imp.` (1–3): impact on the specification if it is (1 = a line, 2 = a
  section, 3 = architecture, principles or several decisions D).

| Priority | When | Work, proportional to risk |
|---|---|---|
| **A** | the entry blocks other entries or an LCA criterion, or `RE ≥ 6` | the steps it needs (step 2) |
| **B** | `RE` is 3 or 4 | closed only with evidence, or deferred with the reason |
| **C** | `RE ≤ 2` | closed with research or a note, without a prototype |

Among equal priorities pick the entry that is cheapest to test. Skip the
entries that need a user decision or missing resources (GPU, credentials
not configured, instance unreachable): mark them `blocked` with the reason
and move to the next.

### 2. Type and criterion

Classify the entry and do only the steps it needs. Types can be combined
(research plus prototype is the most common case); there is still one
criterion.

| Type | When | Result |
|---|---|---|
| **Inventory** | understand what the reference does in an area | rows in `parity.md`; gaps in the specification become backlog entries |
| **Research** | choose between technologies or approaches | comparison with sources, reasoned choice, possibly a prototype entry |
| **Prototype** | verify a technical hypothesis | code run, measurements, verdict |
| **Differential** | verify that a behaviour replicates the reference | same input on reference and prototype, outputs compared |

**Criterion before work.** For every type, before working, write in
`prototypes/NNN-slug/OUTCOME.md` (template in `templates/outcome.md`) the
question, the hypothesis and the success criterion.

- The criterion is numbered, measurable points, with the data used to
  estimate (calibration) and the data used to check (validation). A check
  on calibration data is "in-sample" and does not count for the milestones.
- The criterion is not changed after seeing the results; an ambiguous point counts in
  its strictest reading.
- A criterion taken from a success condition must first pass on the
  reference source and fail on a plainly wrong model; if not, U question.
- If the run measures on a bench or on the product's code, has calibration
  and validation cases or an examiner, or is not deterministic, or if it
  uses a seed or calls an LLM (unless the profile says no), read
  `bench.md` first: a pilot of the bench before the criterion is final,
  calibration and validation kept apart for cases and examiner too, a bench
  faithful to the product, seeds and cases that get spent, LLMs in the test,
  repeated measures.

**Criterion review.** A flaw in the criterion found after the run costs a
repetition. When the run counts for a milestone (LCA 4, IOC, the measure of
a success condition) or the entry has priority A or `Imp.` = 3:

- before running, launch a fresh subagent, on a model no lower than yours
  (`delegation.md`), with `OUTCOME.md` up to the criterion;
- ask it what would make the criterion pass wrongly: a check that cannot
  fail, validation cases already used to calibrate, a changed examiner, a
  sample too small for the threshold;
- fix the criterion before running, or write the limit in the "Scope" line
  of the verdict; record in `OUTCOME.md` what it found.

After the first run that counts (the pilot does not) the criterion is not
touched again.

### 3. Studying the reference (if relevant)

This step, `parity.md` and the entry types `inv` and `dif` apply only if
the profile declares a reference to replicate.

Read `reference.md` and **respect its limits**. In any case:

- **live instances are read-only**: no writes, no command that changes
  state, no heavy load; prefer metadata, schemas, configuration, logs and
  aggregate queries;
- **no real data in the repository**: only schemas, counts, distributions,
  synthetic examples; customers and instances only by the anonymous names
  in `project.md`;
- describe the **behaviour** (what it does, by which rules), not the
  implementation: you replicate the function, not the code;
- for a large codebase delegate the reading to a read-only search subagent
  with precise questions ("how does it compute X, which tables does it
  touch, which edge cases does it handle") and note `file:line` in the
  conclusions (model tier in `delegation.md`).

### 4. Web research (if relevant)

The web tools are those of the harness (`project.md`, "Harness"): load them
if it loads them on request. Decide with `criteria.md`.

- Primary sources first: official documentation, release notes, changelogs,
  the project's issues. Blogs and comparisons only as hints.
- Check the **current stable version and its release date**, maintenance
  status, licence.
- Always look for the **simplest** alternative ("is one more component
  really needed?") and for the most recent one that is gaining adoption.
- **Confidentiality**: only generic technology terms in queries. Never
  names, code, schemas or data of the reference or of customers.
- Note every source with URL and date of access.
- For broad research delegate to a general subagent asking for a comparison
  table with sources, so only the conclusion stays in your context (model
  tier in `delegation.md`).

### 5. Prototype (if relevant)

- **Minimal**: it proves one thing. No final structure, no abstractions, no
  tests beyond the verification itself.
- **Reproducible**: exact pinned versions noted in the outcome, synthetic
  data generated with a fixed seed, a single command to rerun (`run.sh` or
  the line given in `OUTCOME.md`). Tools and environment are in
  `project.md`. A package that does not install is not swapped for a
  similar name (`criteria.md`).
- **Time-boxed**: at most 3 different approaches. If none works the verdict
  is `inconclusive` with the reason: that is a valid result.
- **External services** in containers defined in the prototype folder.
  Nothing is left running at the end of the iteration.
- **Heavy outputs** and data files go in `.gitignore`: the outcome keeps
  the command that makes them again, their hash and the excerpt that
  decides each point; an output that costs money to make again is kept
  compressed. The check script warns on versioned files over 500 KB.
- No destructive operation outside `prototypes/` and the scratchpad.
- **A paid LLM** only if the user authorized it in this session; the
  rules are in `bench.md`.
- **Delegation**: once the criterion is written, writing and running a long
  prototype can go to a lower-tier subagent (`delegation.md`). It returns the single command
  and the real output; the verdict is yours.

### 6. Verdict

Collect the real output (commands and results, shortened but not
rewritten) and give each point of the criterion yes or no.

The verdict is `confirmed` only if every point is yes, `refuted`, `partial`
(list the failed points: each becomes a Q entry or an accepted risk) or
`inconclusive`. A criterion reinterpreted after seeing the data is declared
and caps the verdict at `partial`.

**Independent check.** The same agent writes the criterion, runs the test
and judges it: verdicts that matter need a second reading. It is mandatory
when any of these holds, optional otherwise:

- the entry has `Imp.` = 3;
- the verdict revises a decision D or founds a one-way one (`criteria.md`), or touches a principle;
- the verdict is `refuted`;
- the verdict opens an entry of priority A or moves a change in the plan.

How:

1. Write in `OUTCOME.md` your "Verdict before the check".
2. Launch a fresh subagent, on a model no lower than yours. For `Imp.` = 3
   the reviewer is a human or a model from a different family, if `project.md`
   names one.
3. Give it `OUTCOME.md` up to and including "Results" with the result
   column empty, the code and the output, **not your verdict**.
4. Ask it which verdict follows from the output, the flaw that would
   overturn it (a case not tested, a check that cannot fail), looked for by
   running the code and not only reading it, and what the verdict, even if
   right to the letter, does not prove.
5. Record in `OUTCOME.md`, section "Independent check", the reviewer's
   verdict, the flaws found, what changed and how you resolved a
   disagreement. An unresolved disagreement turns the verdict into
   `partial`.

**Scope of the verdict.** The flaws the reviewer finds are of two kinds:

| Flaw | What it is | What you do |
|---|---|---|
| **counting** | a wrong number, a script that checks less than it claims | fix it and record it |
| **scope** | the run proves less than the question asks: same cases to calibrate and to validate, a changed examiner, fixes tested outside the product, a sample at the edge of the threshold | repeat the measurement without it, or write it in the "Scope" line of the verdict and open the Q entry that closes it |

A reviewer in agreement is not enough: a verdict with a scope limit, for a
milestone or for the measure of a success condition, counts as `partial`
until the entry is closed or the user accepts the risk.

### 7. Updating the specification and closing

Updating the specification is the step that counts: an iteration that does
not change it produced nothing. Surgical edits:

- **[to verify]** becomes **[verified: P-NNN]**, or **[documented:
  source]** if the verification is documentary only, or the new text
  corrected by the evidence;
- a refuted hypothesis is rewritten with the chosen alternative: obsolete
  text does not stay next to the new one;
- a new technical choice is a row in the decision log (`D<n>`, decision,
  why, pointer to `P-NNN`); a revised decision updates its row, and the
  journal says what changed and why;
- new questions go in the specification and in the backlog, with `Prob.`
  and `Imp.`;
- the status at the top ("draft N", date) is updated on every change.

**Limits of autonomy.** You decide the **technical** choices on your own
(libraries, formats, protocols, configuration, structure). Do not change
**scope, principles, out of scope** or the functional requirements of the
reference on your own: if the evidence questions them, add a U question in
`state.md` with your recommendation and the provisional choice you adopt
in the meantime, marked **[provisional: awaiting decision]** in the
specification.

Then close:

1. `state.md`: status of the entry (`closed`, `blocked`, `unresolved`, or
   `deferred` with the reason), new entries, the counters of iterations and
   of iterations without progress (reset it if the specification
   improved), milestones if they changed; if the iteration is a coherence
   review, reset the counter of archived changes. Update the seed register
   (`seeds.md`), if the run used a seed.
2. `journal.md`: one appended entry (template in `templates/journal.md`),
   with the "Delegations" line if you delegated. Within 1,500 characters:
   verdict, what changed and the pointers. The detail is in `OUTCOME.md` or
   in the archived design: the next iteration pays for every line.
3. The extra closing steps of `project.md`.
4. `git status --short`: all expected files must be there, including the
   specification if the journal says it changed. Run the check script of
   `project.md`: if it reports errors or an editing script failed, fix them
   before committing. Read its outcome, not the exit code of a chain: in
   `check | tail && git commit` the exit code is that of `tail`, and the
   commit goes through even if the check fails.
5. A **single commit** on the working branch with the whole iteration:
   `spirale P-NNN: <question> → <verdict>` and a short body with the
   changes to the specification. The subject stays on one line of about a
   hundred characters, because the git log is reread at every start:
   measures and detail go in the body. No attribution lines. No push.
6. Reply in 3–5 lines: question, verdict, what changes in the
   specification, next entry.

## Stopping the loop

Stop (how, for your harness: `project.md`, "Harness") when:

1. LCA criteria 1–4 are met: write the commitment review "LCA proposal" and
   propose moving to implementation;
2. no backlog entry is `open` or `in progress`, and no change is left to
   build;
3. a commitment review is due and the previous one cannot be replaced;
4. 3 consecutive iterations did not improve the specification;
5. a problem needs the user to proceed at all (reference not configured,
   branch in conflict, disk full).

The first four the files show: `check.py --context` ends with a line
`STOP: <reasons>` and exits with 3 when one of them holds (for a commitment
review, when the one waiting is the "LCA proposal" or a replacement). Run
it again after the commit that closes the iteration. The fifth is yours to
judge.

On stopping, update the handoff note (`HANDOFF.md`: what is not merged,
commands to resume; for milestones, backlog and questions it points to
`state.md` without copying them) and present to the user the **pending
questions**, each with your recommendation, and any commitment review to
confirm.
