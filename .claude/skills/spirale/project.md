# Project: <name>

What the `spirale` skill needs to know about this project. It is the only file
to fill in when bringing the skill to a new project (together with
`criteria.md`, if the criteria for technology choices differ). Replace every
`<…>` and remove the sections you do not need.

## Paths

| What | Where |
|---|---|
| Specification | `docs/architecture.md` |
| Reference, state, journal, parity | `docs/spirale/` |
| Commitment reviews | `docs/spirale/reviews/` |
| Prototypes | `prototypes/NNN-slug/` |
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
production".>

## Stakeholders for the success conditions

<Who must be able to say the project succeeded: who uses it, the end
customer, who sells it, who runs it…>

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

## Change plan check

<Command that checks the mechanical part of the change plan after LCA:
D covered, cited Q entries exist, dependencies. Example:
`python3 docs/refinement/check_plan.py`. Remove if there is none.>

## Extra closing steps

<What must be done at every iteration before the commit besides state and
journal: regenerate a diagram, update an index… Remove if not needed.>
