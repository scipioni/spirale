# Seed register

Only if the bench is generated from a seed. One row per seed and per run,
which the skill adds when it closes the iteration. It is looked up by seed
or by run, never read at the start of an iteration. A validation seed whose
measure has been read is spent: for later runs it counts as calibration.
While a run is "in progress" its seed is "validation (in progress)"; on
closing it becomes "validation". A number is spent for every generator: if
the project has several, the run cell names the generator, and a validation
seed is new in the whole table. A reuse found afterwards is declared
"validation (reused)" and counts as calibration. The check script compares
this table with the "Validation data" of every OUTCOME.md and reports a
validation seed already listed for another run.

<!-- Format of a row; the use is calibration, validation, validation (in progress) or validation (reused):
| 1 | validation | P-NNN |
-->

| Seed | Use | Run |
|---|---|---|
