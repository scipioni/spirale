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
- **The counter keeps the pace**: "Changes archived since the last
  coherence review", at the top of `state.md`. The archiving event adds one
  to it; the coherence review resets it. At the third change the check
  script warns: the next action is the review, before proposing other
  changes; from the fourth on it gives an error.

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
the code, in numbered points, and a fresh subagent reviews it as in step 2
of `SKILL.md`: what would make it pass wrongly.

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
- Targeted tests while working, the whole suite once at the end. Every test
  and every command has a time limit, so that one that hangs fails on its
  own instead of holding the session.
- One independent check per change: it is repeated only on a blocking
  finding, and limited to it.
- A change that waits hours on a run is too large or has a test without a
  limit: split it, or fix the test first.
- If `project.md` names a dry run of the product from start to end (no paid
  model), a change that touches its path passes it before it is archived:
  the parts work together only where they are run together.
- The raw outputs of a change's checks follow the rule of the prototypes
  (`.gitignore`, and in the design the excerpt that decides each point);
  the commit that archives it has a one-line subject, like the commit of an
  iteration.

**The change of the run.** The change that carries the run of a milestone
(IOC, or the LCA of an increment) contains only the run: bench, criterion,
measures.

- Fixes to the product and leftovers of earlier changes go in a
  consolidation change that comes before it.
- The criterion is written with the product frozen, and `OUTCOME.md`
  records the commit.
- Until the run is made `OUTCOME.md` declares "Status: in progress" in its
  header and its seed is in the register as "validation (in progress)": the
  check script warns and postpones results, verdict and check to the
  closing, when the line is removed and the seed becomes "validation".
- If the run fails, the fix is another change and the run is repeated with
  new validation data.
