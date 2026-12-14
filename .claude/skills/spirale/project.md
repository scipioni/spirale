# Project: <name>

What the `spirale` skill needs to know about this project. It is the only file
to fill in when bringing the skill to a new project (together with
`criteria.md`, if the criteria for technology choices differ). Replace every
`<…>` and remove the sections you do not need.

## Paths

| What | Where |
|---|---|
| Specification | `docs/architecture.md` |
| Reference, state and its archive, journal (with its month files in `journal/`), parity | `docs/spirale/` |
| Commitment reviews | `docs/spirale/reviews/` |
| Prototypes | `prototypes/NNN-slug/` |
| Reference bench: data of several prototypes, CSV or JSON with the calibration or validation column; for a generated bench, the command that generates it and the calibration and validation seeds; data, not code | `<prototypes/bench.csv>`, if any |
| Implementation after LCA (OpenSpec) | `openspec/`, configured from `templates/openspec-config.yaml` |
| Handoff note | `HANDOFF.md` |

Working branch: `spirale`, from `main`. No push unless the user asks.

## Sections of the specification

Where the parts named by the skill are in the specification.

| Role | Section |
|---|---|
| Scope | <§0> |
| Principles | <§1> |
| Architecture (LCA criterion 2) | <§3–§9> |
| Decision log | <§10> |
| Open questions | <§11> |
| Out of scope | <§12> |

## Reference and confidentiality

<If there is a system to replicate: which one and where its description is
(`docs/spirale/reference.md`). Otherwise remove this section.>

- <Anonymous names to use in versioned files and commit messages for
  customers, instances and hosts; real names stay out of the repository.>
- <What is replicated: the functions, not the code.>

## End-to-end run (LCA criterion 4)

<What must work, from start to finish and with the production model, for the
architecture to count as demonstrated. Example: "from the source to the final
result, correct against the expected values, through approval and execution in
production". Also declare:>

- <Bench: which one, and which known classes of error its cases cover.>
- <Runs per model, and the production model or models.>
- <Admission threshold, written here or in the first OUTCOME.md of the run.>
- <Calibration and validation: which data, or which seeds if the bench is
  generated, serve to estimate and which to check; a validation seed is never
  used to calibrate. Also say which real-world run takes the place of
  validation, if there is one.>
- <Product guarantees the bench triggers (checks, contracts, permissions)
  and those it does not: one not triggered is a scope limit.>
- <Stock of validation cases: where it is, how many unused cases are left,
  when it is refilled.>
- <Scale of the first real use (tables, rows, files, people) and scale of
  the bench: an order of magnitude less is a scope limit.>
- <Dry run of the product from start to end with no paid model, if there
  is one, and its command: a change that touches its path passes it before
  it is archived.>

<A bench smaller than a success condition's is an accepted risk to record in
state.md.>

## Seed register

<Only if the bench is generated from a seed. One row per seed and per run,
which the skill adds when it closes the iteration. A validation seed whose
measure has been read is spent: for later runs it counts as calibration.
While a run is "in progress" its seed is "validation (in progress)"; on
closing it becomes "validation". A number is spent for every generator: if
the project has several, the run cell names the generator, and a validation
seed is new in the whole table. A reuse found afterwards is declared
"validation (reused)" and counts as calibration. The check script compares
this table with the "Validation data" of every OUTCOME.md and reports a
validation seed already listed for another run.>

| Seed | Use | Run |
|---|---|---|
| <1> | <calibration \| validation \| validation (in progress)> | <P-NNN> |

## Stakeholders for the success conditions

<Who must be able to say the project succeeded: who uses it, the end
customer, who sells it, who runs it… If the product has an interface, its
users have at least one success condition about its use.>

## Prototype environment

- <Language and tools. Example: Python with `uv`, single scripts with inline
  dependencies (PEP 723) run with `uv run`.>
- <Containers: Podman or Docker, how to start them and how to stop them at the
  end of the iteration. Quirks of the machine.>

## Authorized LLM models

Authorizations are valid as recorded in `state.md`; this is how to use them.

- **Paid**: <model, spending cap per iteration, how the code enforces it,
  where the key is read from without printing it>. Remove if there are none.
- **Local**: <model and endpoint>. Also useful as a reviewer from a different
  model family in the independent check.

## Models per task

<Optional. Which model does the work the skill may delegate ("Delegation and
model tiers"). Without this section every subagent uses the session's model.
Start cautious and lower a tier when the commitment reviews show that the
delegations hold.>

| Tier | Model (`model` parameter of the Agent tool) |
|---|---|
| cheap | <haiku> |
| middle | <sonnet> |
| main | the session's: no parameter |

| Task | Tier |
|---|---|
| Inventory: reading the reference | <cheap> |
| Web research | <middle> |
| Prototype: writing and running, once the criterion is written | <middle> |
| Criterion review, independent check, reading of the coherence review | main; never lower |

<Project subagents, if any (`.claude/agents/`): name, role, tier. Their
standing limits are written there once (`delegation.md`).>

## Ways of working

<Optional. If the project uses the two modes (`two-modes.md`): the areas of
the heavy mode and of the light one, the living list of defects, the
instance the person tries. Remove the section if all work follows the heavy
mode.>

- Heavy mode: <areas, for example guarantees, numbers, data, security>
- Light mode: <areas, for example interface, user experience, agent>
- Living list of defects: <`docs/experience.md`>
- Instance for the person: <where it is, how it is regenerated>
- Disposable instance for automated tests and measurements: <how it is
  created and removed; the person's instance is never used for them>

## Autonomy after LCA

<How far the agent goes without asking, once LCA is reached: only the change
plan; plan and implementation; up to the release. Whether it may commit and
push, and with which spending cap. If missing, only the plan.>

## Check script

Checks the mechanical part of state, journal, specification, `OUTCOME.md`
and, after LCA, the change plan; exit 1 on errors. Run it from the project
root, with the paths of this page:

`python3 .claude/skills/spirale/templates/check.py`

With `--context [ID …]` it runs no check and prints what an iteration needs
to start, or where the given IDs are cited, with `file:line`. Next to it,
`archive-journal.py` moves the older journal entries to `journal/YYYY-MM.md`
(same `--root` and `--spirale`; `--keep N`, `--dry-run`), and
`session-cost.py` adds up the tokens of the sessions from the transcripts
of the harness (`--from YYYY-MM-DD`), for the commitment review.

<If the paths differ: `--spec`, `--spirale`, `--prototypes`, `--project`.
If the project started with older templates: `--prototypes-from N`, with N
the first prototype written with the current templates, and `--journal-from
YYYY-MM-DD`, with the date of the first journal entry in the current format,
and `--cap-from YYYY-MM-DD`, with the date from which the cap on the length
of an entry counts (without it, from `--journal-from`).>

## Extra closing steps

<What must be done at every iteration before the commit besides state and
journal: regenerate a diagram, update an index… A step listed here is paid at
every iteration: a derived document that carries no state, plan or open
questions is regenerated only when what it shows changes. Remove if not
needed.>
