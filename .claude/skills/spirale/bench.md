# Spirale: bench, seeds and LLMs in a run

Part of the procedure of `SKILL.md`. Read it before writing the criterion of
a run that measures on a bench or on the product's code, has calibration and
validation cases or an examiner, or is not deterministic; and, unless the
profile of `project.md` says no, of a run that uses a seed or calls an LLM.

**Pilot of the bench.** Before the criterion is final, and before its
review, a run of a few minutes on throwaway data shows that the bench can
decide. On one project 12 runs out of 28 ended `inconclusive`, about eight
of them because of the bench, the controls or the load of the machine, not
of the hypothesis: nobody had tried the bench, only read the criterion.

- **End to end**: the single command goes from the data to the table of the
  points, analysis script included, on the smallest case.
- **The controls can fail**: the plainly wrong variant (the check removed,
  the empty model, the wrong expected value) fails the points it must fail,
  and the right one can pass them.
- **The machine is free enough**: for a measure of time or load, two equal
  runs give the spread; if it is wider than the margin of the threshold,
  the bench does not decide. Free the machine, lengthen the measure or
  change what is measured, before running.
- **It counts as calibration**: the cases and seeds it reads are spent, and
  its numbers are not in the results. It may correct bench, points and
  thresholds, because no run that counts exists yet; after that run the
  criterion is no longer touched.
- One line in `OUTCOME.md` ("Bench pilot"): what ran, what it corrected.
  If the pilot fails twice for the bench, the bench is a question of its
  own: a smaller run, or a Q entry.

**Cases and examiner.** Calibration and validation are kept apart for the
data, for the **cases** and for the **examiner**.

- If the measurement uses the same tasks you calibrated on and only the
  data change, say so: the verdict holds for new data, not for new tasks.
- What judges (expected values, simulated person, judging script) stays the
  same between calibration and measurement; if you change it, at least one
  repetition of the measurement uses the original.

**A bench faithful to the product.** A bench that bypasses the product's
guarantees, path or scale measures a product that does not exist. Each of
these three conditions, when it is not met, is a scope limit of the verdict (`SKILL.md`, step 6):

- **Guarantees.** The bench triggers the product's guarantees that the
  measurement touches (checks, contracts, permissions, approvals) with the
  same tools a real person uses. `project.md` lists the guarantees the
  bench triggers and those it does not.
- **Path.** Once the code an entry touches exists, the prototype runs it
  through the product's own path (its tools, its sandbox, its output
  layers), not through a wrapper beside it.
- **Scale.** `project.md` declares the scale the product must hold at its
  first real use (tables, rows, files, people). A bench an order of
  magnitude smaller is a scope limit, and the first run at that scale is a
  backlog entry, before the milestone that depends on it.

**One bench file.** Reference data used by several prototypes live in a
single versioned file (CSV or JSON), with a calibration or validation
column. Prototypes and product tests read it, they do not copy it.

**Seeds and cases get spent.**

- If the bench is generated from a seed, the calibration seeds and the
  validation seeds are the ones declared in `project.md`; a validation seed
  is never used to calibrate.
- A validation seed whose measure you have read is spent: for later runs it
  counts as calibration.
- A number is spent for every generator of the project: a validation seed
  is new in the whole seed register (`seeds.md`, next to `state.md`;
  template in `templates/seeds.md`). Reserve it there before the run; the
  register gives the use and the run of every seed, and you update it on
  closing.
- Look the register up by seed or by run (`grep`); do not read it at the
  start.
- A project whose register is still a section of `project.md` keeps it
  there: the check script reads the section as long as `seeds.md` does not
  exist.
- Validation cases get spent too: `project.md` keeps for every bench a
  stock of cases never used. When it no longer suffices for a run, writing
  new ones is a backlog entry, before the next run that counts.

**An LLM in the test.**

- A paid LLM only if the user authorized it in this session (models and
  caps in `project.md`). The cap is enforced by code, not by the prompt.
- The key is passed only to the process, never printed, saved or logged;
  after the run check that it appears in no file.
- Only synthetic data goes to any model.
- Log every tool input (SQL included): without it a model error cannot be
  explained.
- The actual cost goes in the outcome.

**Non-deterministic measures** (an LLM agent, a system under load). One run
per variant is not enough.

- Before fixing, measure the spread with the code unchanged (at least two
  runs) and write it in the outcome.
- Instrument before fixing: a failure the trace does not explain cannot be
  fixed.
- A fix is credited only if the trace shows it fired in the improved runs;
  an improvement within the spread is not an improvement.

**What did not run.** A case that did not run (a timeout, a quota, a crash
of the harness) stays in the count as failed, or the run is repeated:
dropping it measures a smaller bench than the one declared.
