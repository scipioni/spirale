# Project: <name>

What the `spirale` skill needs to know about this project. It is the only file
to fill in when bringing the skill to a new project (together with
`criteria.md`, if the criteria for technology choices differ). If the skill is
among the user's, copy this file next to `state.md` and fill in the copy.
Replace every `<…>` and remove the sections you do not need.

## Profile

What this project has. A "no" row turns off the rules of that feature;
without this section all of them hold, so a project that already uses the
skill does not have to add it. The check script reads it to say which parts
of the skill to read at the start: without it, `two-modes.md` and
`sessions.md` are read at every start, so adding it pays.

| Feature | yes/no |
|---|---|
| Reference to replicate | <yes/no> |
| LLM in the product or in the runs | <yes/no> |
| Bench generated from seeds | <yes/no> |
| Multiple sessions on the same repository | <yes/no> |
| Two ways of working | <yes/no> |
| User interface | <yes/no> |

## Paths

| What | Where |
|---|---|
| Specification | `docs/architecture.md` |
| Reference, state and its archive, journal (with its month files in `journal/`), parity | `docs/spirale/` |
| Commitment reviews | `docs/spirale/reviews/` |
| Seed register, if the bench is generated from a seed (template in `templates/seeds.md`): looked up by seed or by run, not read at start | `docs/spirale/seeds.md` |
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

## Stakeholders for the success conditions

<Who must be able to say the project succeeded: who uses it, the end
customer, who sells it, who runs it… If the profile declares a user
interface, its users have at least one success condition about its use.>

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

## Harness

<Which agent runs the skill, and how it does what the skill asks for without
naming a tool: stopping the loop, the web tools, subagents and their model,
the handoff kit, the cost of the sessions. Keep the block of your harness and
delete the others.>

**Claude Code**

- Loop, one session per iteration, the default: `templates/loop.sh` (`claude -p`), each
  from an empty context, until `check.py --context` exits with 3 or an
  iteration ends with a line `STOP: <reason>`. To stop, end your answer
  with that line.
- Loop in a single session, only for two or three iterations you want to
  watch: `/loop /spirale`, stopped with `ScheduleWakeup` and `stop: true`.
  The context grows with every iteration and is reread at every request: on
  one project the main session read 83% of the tokens of the refinement. By
  hand too, start a new session (or `/clear`) for each iteration and each
  change: the files hold the state.
- Web: `WebSearch` and `WebFetch`, loaded with ToolSearch if they are deferred.
- Subagents: the Agent tool, `Explore` to read code, `general-purpose` for
  research; the model in its `model` parameter (tiers in "Models per task");
  one agent per tier in `.claude/agents/` (templates in
  `templates/claude/agents/`), with the step limit in its prompt and
  `maxTurns` set above it as the guard the harness enforces; project
  subagents go there too, with the same two limits. For the built-in
  agents the step limit is only in the brief, and nothing enforces it.
  At the limit the tool suggests resuming the agent with `SendMessage`,
  which gives it the whole limit again: launch a fresh one from its note
  or from the diff instead. Not a fork of the session (`delegation.md`).
- Handoff kit: `.claude/commands/handoff.md`, and the SessionStart hook
  `.claude/hooks/handoff-start.sh` wired in `.claude/settings.json`.
- Session cost: `templates/session-cost.py` (transcripts in
  `~/.claude/projects/`).

**opencode**

- Loop: opencode has none; `SPIRALE_AGENT=opencode templates/loop.sh` runs
  one iteration per session (`opencode run`) until `check.py --context` exits with 3 or an
  iteration ends with a `STOP: <reason>` line. To stop, end the answer with
  that line.
- Web: `webfetch`, and a search tool if a plugin provides one; always loaded.
- Subagents: the `task` tool (`subagent` in the V2 runner), `explore` to
  read code, `general` for research. A tier is an agent defined once in
  `.opencode/agents/` (templates in `templates/opencode/agents/`) with its
  `model` and its `steps`: you choose the tier by naming the agent. The
  step limit is written in the agent's prompt, and `steps` is the guard
  the harness enforces. Project subagents go in `.opencode/agents/`.
- Handoff kit: `.opencode/commands/handoff.md`, and the plugin
  `.opencode/plugins/handoff-start.ts`, which runs the same hook script.
- Session cost: `templates/session-cost.py --opencode`.

**pi**

- pi does not look for skills in `.claude/skills/`: it finds this one
  through the link `.agents/skills/spirale`. By hand: `/skill:spirale
  [question]`, in a new session (`/new`) for each iteration.
- Loop: pi has none; `SPIRALE_AGENT=pi templates/loop.sh` runs one
  iteration per session (`pi -p`) until `check.py --context` exits with 3
  or an iteration ends with a `STOP: <reason>` line. To stop, end the
  answer with that line. pi asks for no permission: the limits are those of
  the account it runs under.
- The rest comes from the extension `.pi/extensions/spirale.ts`, loaded once
  the project is trusted.
- Web: `web_search` (through the `claude` command, on its subscription) and
  `web_fetch`; always loaded.
- Subagents: the `subagent` tool (`agent`, `prompt`) of the extension, which
  runs them in `@tintinweb/pi-subagents` (`pi install
  npm:@tintinweb/pi-subagents`) and waits for their end. The delegations of
  the spirale use this one, not the package's `Agent` tool. The agents are in
  `.pi/agents`, a link to `.claude/agents` (templates in
  `templates/claude/agents/`): you choose the tier by naming the agent.
  `model` is a name such as `sonnet`, looked up in the session's provider and
  then in `claude-code`, or a whole `provider/id`; the step limit is in the
  agent's prompt, and `max_turns` is the guard the package enforces (plus up
  to 5 steps to wrap up); Claude Code reads `maxTurns` in the same file: keep
  the two equal. Several calls in one message run in parallel; a subagent
  always starts empty, is not resumed and launches no others. `/agents` shows
  them live.
- Handoff kit: `.pi/prompts/handoff.md`; the extension loads the note with
  the hook script `.claude/hooks/handoff-start.sh`.
- Session cost: `templates/session-cost.py --pi`.

## Models per task

<Optional. Which model does the work the skill may delegate ("Delegation and
model tiers"). Without this section every subagent uses the session's model.
Start cautious and lower a tier when the commitment reviews show that the
delegations hold.>

| Tier | Model (how it is passed: "Harness") |
|---|---|
| cheap | <haiku> |
| middle | <sonnet> |
| main | the session's |

| Task | Tier |
|---|---|
| Inventory: reading the reference | <cheap> |
| Web research | <middle> |
| Prototype: writing and running, once the criterion is written | <middle> |
| Change: code and tests of a group of tasks, once specs and design are written | <main; middle for groups that touch no guarantee, when the reviews show that the delegations hold> |
| Criterion review, independent check, reading of the coherence review | main; never lower |

<Project subagents, if any (in the harness's agents folder): name, role,
tier. Their standing limits are written there once (`delegation.md`).>

## Ways of working

<Optional. If the project uses the two modes (`two-modes.md`): the areas of
the heavy mode and of the light one, the living list of defects, the
instance the person tries. Remove the section, and put "no" in the profile, if all work
follows the heavy mode.>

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

`python3 ~/.claude/skills/spirale/templates/check.py`

(`.claude/skills/spirale/…` if the skill is copied into the project).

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
