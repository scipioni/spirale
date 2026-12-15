# Spirale: two modes and improvement cycles

Part of the procedure of `SKILL.md`. Read it when the profile of
`project.md` declares the two ways of working: at the start and before
opening an improvement cycle.

**Why two modes.** The heavy mode (iterations, OpenSpec changes, runs with
the criterion written first, reviews) protects where a mistake is costly and
invisible: guarantees, numbers, data, security. Applied to the interface, the
user experience or an agent's behavior it costs more than it protects and
misses what matters: a product can pass every milestone and be unusable.

**The light mode.**

- direct changes, with the tests they need, without changes or reviews;
- tried on an always-on instance the person can use; automated tests and
  measurements never run on it but on a disposable one, and the commands
  that wipe or recreate an instance refuse the person's unless asked
  explicitly;
- a short loop with the person: show, fix, show again;
- a single living list of defects (named in `project.md`), updated at every
  step, instead of Q entries, `OUTCOME.md` and journal entries for every
  change;
- similar systems and external sources as lessons filtered through the
  project's goals, never to be copied.

**The boundary.** The user decides the areas of each mode, and they are in
`project.md`. A light change that touches a heavy area (a check, a piece of
data, a guarantee) stops: it becomes a change or a Q entry. For an
increment that falls wholly in a light area the user may set a usage test
as its finish line, in place of the LCA criteria. The journal
records only the events that matter (a decision, the closing of a cycle),
not every step.

**Improvement cycles.** The light mode has no milestones, and without a
finish line fixing goes on forever. Before opening a cycle (hardening an
agent, making a page faster) write the **exit criterion** and have the user
confirm it:

- the measures and thresholds, with how many consecutive runs must meet them
  (for non-deterministic measures see `bench.md`);
- what must not get worse;
- a cap on time or spending.

Every fix is measured before and after on the same bench. When the criterion
is met, the cycle closes with an event in the journal. If three rounds of
fixes in a row do not move the measure beyond the spread, the cycle stops
and goes back to the user with the causes found.

**The cycle's bench.** A cycle that measures on a bench follows its rules
(`bench.md`): calibration and validation cases kept apart, a
stock of cases never used, a bench faithful to the product. A case looked at
to fix something becomes calibration.

**The cost of a cycle.** In a cycle the time goes into measurements, not
code: a non-deterministic measure must be repeated, and every fix in the
long tail reveals another. To keep the cycle from growing on its own:

- **a two-speed bench**: to see whether a fix works, a quick run on the
  failing cases alone is enough; full, consecutive runs are only for
  closing the exit criterion;
- **fixes in batches**: collect the causes from several runs and fix them
  together, then measure once, instead of one run per fix;
- **independent measurements in parallel**, when they do not compete for
  the same resource;
- **proportionate writing**: one line per fix in the cycle's log; the
  handoff note and the diary at the end of the day or at closing.
