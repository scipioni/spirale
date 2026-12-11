# Spirale: after LCA

Part of the procedure of `SKILL.md`. Read it at every iteration and at every
event once LCA is confirmed (top of `state.md`): it says how new entries come
in, how the change plan is kept and when implementation is finished (IOC).

**Entry after LCA.** Every new entry states in its text which P, D or
evidence it touches ("Touches: …"). If it contradicts none of them it goes in
"After LCA". If it contradicts one (for a user decision see "Events outside
an iteration" in `SKILL.md`), it does not go in "After LCA": either it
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
  condition measured on the product, or an accepted risk; if the product
  has an interface, a **usage test**: a person of the usage stakeholder
  carries out the main tasks on the product and calls it usable; the user's
  confirmation. The usage test does not wait for IOC: as soon as a page can
  be used the person tries it, and the defects found follow the light mode
  (`two-modes.md`).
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
  the product frozen, and `OUTCOME.md` records the commit. Until the run
  is made `OUTCOME.md` declares "Status: in progress" in its header and its
  seed is in the register as "validation (in progress)": the check script
  warns and postpones results, verdict and check to the closing, when the
  line is removed and the seed becomes "validation"; if the run
  fails, the fix is another change and the run is repeated with new
  validation data. The check script warns when a change not yet archived
  gathers more than five open Q entries: split it.
- **After LCA the counter keeps the pace**: "Changes archived since the last
  coherence review", at the top of `state.md`. The archiving event adds one
  to it; the coherence review resets it. At the third change the check
  script warns: the next action is the review, before proposing other
  changes; from the fourth on it gives an error.
