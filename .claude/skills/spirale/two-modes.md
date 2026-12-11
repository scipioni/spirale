# Spirale: two modes and improvement cycles

Part of the procedure of `SKILL.md`. Read it when `project.md` declares the
ways of working and before opening an improvement cycle.

**Why two modes.** The heavy mode (iterations, OpenSpec changes, runs with
the criterion written first, reviews) protects where a mistake is costly and
invisible: guarantees, numbers, data, security. Applied to the interface, the
user experience or an agent's behavior it costs more than it protects and
misses what matters: a product can pass every milestone and be unusable.

**The light mode.**

- direct changes, with the tests they need, without changes or reviews;
- tried on an always-on instance the person can use;
- a short loop with the person: show, fix, show again;
- a single living list of defects (named in `project.md`), updated at every
  step, instead of Q entries, `OUTCOME.md` and journal entries for every
  change;
- similar systems and external sources as lessons filtered through the
  project's goals, never to be copied.

**The boundary.** The user decides the areas of each mode, and they are in
`project.md`. A light change that touches a heavy area (a check, a piece of
data, a guarantee) stops: it becomes a change or a Q entry. The journal
records only the events that matter (a decision, the closing of a cycle),
not every step.

**Improvement cycles.** The light mode has no milestones, and without a
finish line fixing goes on forever. Before opening a cycle (hardening an
agent, making a page faster) write the **exit criterion** and have the user
confirm it:

- the measures and thresholds, with how many consecutive runs must meet them
  (for non-deterministic measures see `SKILL.md`, step 5);
- what must not get worse;
- a cap on time or spending.

Every fix is measured before and after on the same bench. When the criterion
is met, the cycle closes with an event in the journal. If three rounds of
fixes in a row do not move the measure beyond the spread, the cycle stops
and goes back to the user with the causes found.

**The cycle's bench.** A cycle that measures on a bench follows its rules
(`SKILL.md`, steps 2 and 5): calibration and validation cases kept apart, a
stock of cases never used, a bench faithful to the product. A case looked at
to fix something becomes calibration.
