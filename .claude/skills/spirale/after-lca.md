# Spirale: after LCA

Part of the procedure of `SKILL.md`. Read it at every iteration and at every
event once LCA is confirmed (top of `state.md`): it says how new entries come
in, how the change plan is kept and when implementation is finished (IOC).
Implementation proceeds by changes with OpenSpec (`openspec/`), outside this
skill, as far as `project.md` allows; the two sides meet in `state.md`.

## New entries

- Every new entry states in its text which principle, D or evidence it
  touches ("Touches: …"). If it contradicts none of them it goes in "After
  LCA".
- If it contradicts one (for a user decision see "Events outside an
  iteration" in `SKILL.md`), it does not go in "After LCA": either it
  becomes priority A and reopens LCA, or it joins an **increment**.
- Every A or B entry in "After LCA" says in its text before which change it
  must close ("Before change N"): if that change is archived with the entry
  still open, the check script gives an error.
- A change that meets a technical uncertainty opens an entry in "After LCA"
  that names the change and asks for one iteration (`/spirale <entry>`):
  the usual steps, and the change's design cites the `OUTCOME.md`. Even
  when the measurement runs on the change's code, the iteration has its own
  journal entry and its own commit, before the commit that archives the
  change.

## Increments

An increment has its own milestones (LCO and LCA with the same criteria,
limited to the increment's entries), recorded at the top of `state.md`.

- When it opens, every criterion of its LCO and of its LCA gets at once the
  entry or the U question that closes it, the end-to-end run included (made
  on a prototype before the increment's changes exist, it has a scope
  limit).
- No milestone is "yes" without its criteria: an increment with no
  technical uncertainty says so ("no A or B entry") and the user confirms
  it.
- It is refined after the implementation of the previous milestone; the
  milestone already reached stays valid for what it covers.
- Its changes enter the plan at its LCA; until then its entries carry its
  success conditions.
- It closes with its own IOC: the same criteria, limited to its changes and
  success conditions, with the run repeated on the product.

## Change plan

Section "Implementation" of `state.md`: the ordered list of changes that
build the architecture, each with the D and Q it covers.

- Every decision D is in at least one change or is deferred with the
  reason.
- Every success condition sits in the change that measures it on the
  product (the plan row cites its code, or the condition's measure names
  the change or one of its Q entries), or is an accepted risk.
- The plan is **coherent** when every change uses only what it and the
  changes it depends on build, and every open entry Q sits in the change
  that writes the code it touches. It is checked when the plan is written,
  at every coherence review and before proposing each change (proposal
  rule in `templates/openspec-config.yaml`).
- The check script named in `project.md` does the mechanical part: D and success conditions
  covered, cited Q entries exist, dependencies point to earlier changes
  with no cycles, no archived change depends on one still to do. It warns
  when a change not yet archived gathers more than five open Q entries:
  split it.
- **Functions first**: the plan puts first the changes that add functions;
  polish waits for its block at the end of the increment ("Polish at the
  end").
- **The counter keeps the pace**: "Changes archived since the last
  coherence review", at the top of `state.md`. The archiving event adds one
  to it; the coherence review resets it. At the fifth change the check
  script warns: the next action is the review, before proposing other
  changes; from the sixth on it gives an error. Before LCA the review stays
  every five iterations.

## Polish at the end

A flaw or a leftover is **structural** when it violates a guarantee, gives a
wrong number, touches data or security, or blocks a later change or the run
of a milestone: it is fixed at once, in the next change that touches that
code or in a consolidation change.

Every other one is **polish**: text and form of the outputs, experience of
use, counting leftovers of a bench that change no verdict, cleanups.

- It does not open a consolidation change at once: it goes in a list, the
  light mode's list of defects for the experience (`two-modes.md`), the
  "Polish" section of `state.md` for the rest, one row each with where it
  was found.
- The list is done in a single block at the end of the increment, before
  the run or the commitment review of its milestone: in the consolidation
  change that precedes the run, in light mode for the experience.
- An item that turns out to block something is structural: it moves to the
  plan or to "After LCA".

**Fix without simulating.** A clear, contained flaw, structural or polish,
whose fix can be understood by reading the code, is fixed at once with one or
two targeted tests: no run with the model, no bench measure, no mutant
campaign and no extra review round to confirm it. Runs with the model and
measures serve milestones and effects that the code alone does not show. A
flaw in a number or a guarantee keeps its red test first and the independent
check where it is mandatory, in one round.

**Long runs on real cases.** A bench of real cases where an agent session
lasts close to an hour is the slowest loop of the project: aim at the goal
with as few runs as possible.

- Read the trace of the last run to find every point where the thread is
  lost, fix them all with targeted tests, then one run: not one run per fix.
- Before spending on a run, check the fix deterministically on the real data
  when you can (a new reader on the real files against the totals the person
  knows): seconds, no model.
- Before a run that depends on remote sources, a connectivity probe of each
  source (a handshake, seconds). A run in which a source fell halfway is
  thrown away, not read as a flaw of the agent.
- A run is a step of its own, after the commit, and the user may stop it:
  leave nothing running (instance, tunnel) when it ends or is interrupted.

## IOC

Implementation is finished when all of these hold:

1. every change in the plan is archived or deferred by the user;
2. no open entry of priority A, or an accepted risk;
3. the end-to-end run is repeated on the product with the same bench and
   the same threshold;
4. every success condition is measured on the product, or is an accepted
   risk;
5. if the profile declares a user interface, a **usage test**: a person of the usage
   stakeholder carries out the main tasks on the product and calls it
   usable;
6. the user confirms.

The usage test does not wait for IOC: as soon as a page can be used the
person tries it, and the defects found follow the light mode
(`two-modes.md`).

## Rules for a change

**The criterion comes before the code.** A change that touches a
guarantee, a number or data (the heavy areas of `project.md`, if it
declares the modes) writes its acceptance criterion in the design before
the code, in numbered points. A fresh subagent reviews it before the code,
as in step 2 of `SKILL.md` (what would make it pass wrongly), only for the
run of a milestone, an entry of priority A or `Imp.` = 3. Otherwise red
tests first and mutants on the guarantees are enough: every point on a
guarantee has a test that fails when its check is removed or inverted.

- The criterion covers only what the change can break: measurable points
  on the guarantees it touches, not a second specification of the change
  (the behavior is in its specs). As a guide it stays within about 40
  lines; beyond that the design says why.
- The new tests are first run on the code as it was, where they must fail.
- On archiving, the design records the outcome point by point and the
  corrections made to the criterion along the way, with the reason; the
  journal event points to it and does not copy it.
- Runs that decide a point and share a resource (a port, a container, a
  GPU) go one after the other: a failure born of overlapping runs is
  repeated alone before it counts as a failure or is brought to the user as
  an exception.

**Small changes, short waits.**

- A change takes one entry, or one part of it: the part in heavy mode apart
  from the light one, and a measurement with a model as a step of its own,
  after the commit of the code it measures.
- Tests in proportion: targeted tests and those of the package touched,
  while working and on closing; also those of the packages that use it when
  the change touches shared code (a protocol, a port, a configuration); the
  whole suite only before a push. Inside a subagent only quick targeted
  tests: no containers, images to rebuild or instances. Every test and
  every command has a time limit, so that one that hangs fails on its own
  instead of holding the session.
- An independent check only where it is mandatory (step 6 of `SKILL.md`):
  `Imp.` = 3, a guarantee touched, a verdict that revises a D or touches a
  principle, `refuted`, an A entry or a move in the plan. Exit rule: at
  most two rounds, the second only on a blocking finding and limited to it.
- A change does not wait hours on a run: it is too large, has a test without
  a limit, or holds a long measure that goes in the queue (below). Split it,
  or fix the test first.
- If `project.md` names a dry run of the product from start to end (no paid
  model), a change that touches its path passes it before it is archived:
  the parts work together only where they are run together. This run of the
  whole, or the one on the throwaway instance, is launched by the
  orchestrator once, at the end of the change or of the group of changes in
  parallel: not at every part, nor to confirm a fix that reading the code
  shows.
- A change that alters who runs a path or with which permissions (a session
  that moves from a person to an agent) updates in the same commit the code
  of the run that exercises it: otherwise the next run fails because of the
  bench, not the product.
- The raw outputs of a change's checks follow the rule of the prototypes
  (`.gitignore`, and in the design the excerpt that decides each point);
  the commit that archives it has a one-line subject, like the commit of an
  iteration.

**Implementing with subagents.** The session that leads the change keeps
the specs, the design and the judgment; the code of a long change is
written by fresh subagents (`delegation.md`); a small change (few files,
an obvious edit) you do yourself, with no subagents.

- Divide the tasks of the change into groups that end within the step limit, each with
  the files it touches. Groups on disjoint files run in parallel; those that
  share a file go one after the other, or to the same subagent.
- The brief gives the tasks of the group, the paths of design and specs with
  the points that hold for it, the files it may touch, the test command with
  its time limit. The subagent writes the tests first and returns their
  output, red and then green; it does not commit, does not tick tasks and
  does not touch `state.md` or the journal.
- You rerun the tests, read the diff, tick the tasks. The tier is in
  `project.md`, "Models per task".
- The order at the end: targeted tests and mutants, then the independent
  check where it is mandatory, then its fixes, then the whole suite if it is due, and
  the measures last. A check that finds a flaw after a long measure throws
  the measure away.

**Long measures.** A measure of an hour or more (memory over time,
endurance, a night of load) stays out of the change.

- The change carries the script of the measure, tried for a few minutes, and
  a row in the "Long measures" section of `state.md`: command, duration,
  the Q entry it closes, by when. The point it decides is a scope limit in
  the design ("measured later: Q<n>"), and the change is archived.
- The queue runs when the machine is free (at night, between two changes),
  one measure at a time, on a commit written down. Its outcome is an event
  in the journal; if it fails, it opens a Q entry.
- The run of a milestone does not start with a measure it depends on still
  in the queue, unless the user accepts the risk.

**Changes in parallel.** Up to three changes run together when they touch
disjoint packages or files, and not the same instance.

- Each works in a git worktree of its own, on a branch from `main`. The
  worktree may start from an old base: the subagent runs `git rebase main`
  as its first step, before reading `state.md` or the code.
- The orchestrator, the session that launched them, integrates them on
  `main` one at a time: rebase on `main`, targeted tests and those of the
  package, a fast-forward merge, then removal of the worktree and the
  branch. A conflict or a red test sends the change back to its worktree.
- Two changes merged without errors can together break a shared inventory
  (a closed list checked by a test: commands, tools, files) that neither
  sees on its own: after the second is merged, rerun the inventory tests.
- Counters, `state.md` and the journal are updated only by the
  orchestrator, in series, after each merge; a change in a worktree does
  not touch them.
- A change that turns out to touch the files of another stops until that
  one is merged.
- At the end of the work no worktree or branch of a merged or abandoned
  change is left (`git worktree list`, `git branch`).

**The change of the run.** The change that carries the run of a milestone
(IOC, or the LCA of an increment) contains only the run: bench, criterion,
measures.

- Fixes to the product, leftovers of earlier changes and the polish list
  go in a consolidation change that comes before it.
- The criterion is written with the product frozen, and `OUTCOME.md`
  records the commit.
- Until the run is made `OUTCOME.md` declares "Status: in progress" in its
  header and its seed is in the register as "validation (in progress)": the
  check script warns and postpones results, verdict and check to the
  closing, when the line is removed and the seed becomes "validation".
- If the run fails, the fix is another change and the run is repeated with
  new validation data.

## Git and tools

- The formatter only on the files within its scope: run on a file its
  configuration excludes or on a folder with a style of its own, it
  reformats the whole file and the diff hides the change.
- After an important commit, `sync`: a sudden reboot can leave empty
  objects in the repository. To repair it: a copy of `.git`, the empty
  objects moved out, the ref set to the last sound commit, the index
  rebuilt, a clean `git fsck`.
- Before a push, only when the user asks, the commits are squashed by
  thread (a change, a run, a review). The squash loses the order that
  showed seed and criterion were fixed before the measure: the message of
  the squashed commit lists the original commits with their dates, or a
  local tag, never pushed, keeps them.
