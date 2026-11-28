# Spirale: evidence-driven design

A method for building a project's specification with an agent, verifying every choice before writing the code.

[![Spirale: the method on one page](docs/spirale.svg)](docs/spirale.pdf)

*The method on one page: [A4 PDF](docs/spirale.pdf) · [SVG](docs/spirale.svg) · [Italiano](it/README.md)*

The operating procedure is a skill for Claude Code, in `.claude/skills/spirale/`: copy it into your project, fill in `project.md` and launch it with `/loop /spirale`. See [Starting on a new project](#starting-on-a-new-project).

## In short

```mermaid
flowchart LR
  subgraph P["Person"]
    direction TB
    P1["Scope, principles,<br/>success conditions"]
    P2["Answers the U questions,<br/>confirms commitment reviews,<br/>authorizes spending"]
  end
  subgraph S["Spirale · one turn = one iteration = one commit"]
    direction LR
    A["1 · Choose<br/>the riskiest open question<br/>RE = P × I"] --> B["2 · Criterion<br/>hypothesis and threshold,<br/>fixed before running"]
    B --> C["3 · Evidence<br/>inventory · research ·<br/>prototype · differential"]
    C --> D["4 · Verdict<br/>independent check<br/>when it matters"]
    D --> E["5 · Specification<br/>to verify → verified,<br/>decisions D, new questions"]
    E -- "next turn" --> A
  end
  P1 -- "LCO" --> A
  E -- "every 5 turns:<br/>commitment review" --> P2
  P2 -- "course confirmed<br/>or corrected" --> A
  E -- "LCA: no open A question,<br/>every decision backed,<br/>end-to-end run" --> Z(["Specification ready<br/>for implementation"])
  Z -- "change plan" --> O(["OpenSpec:<br/>change → code → IOC"])
```

An agent works in a loop, one question at a time. On each turn it picks the riskiest question still open, settles it with evidence (a small prototype, a primary source, the study of a reference system) and updates the specification. The person decides scope, principles, requirements and spending; the agent decides the technical choices. The loop ends at a declared milestone, when the specification is ready for implementation.

The product is **the specification**, not the code: prototypes are throwaway and exist only to decide.

**When to use it**

- a new project with many technical uncertainties (architecture, libraries, performance, security);
- the rebuild of an existing system whose functions must be replicated (the "reference");
- a choice between technologies that must be justified with measurements and sources, not preferences.

**When not to use it**

- small changes to code already in production and covered by tests;
- product or market questions, which no technical prototype can answer;
- projects whose specification is already decided and only needs implementing: there you start straight from OpenSpec.

## Principles

1. **Evidence before opinions.** Every technical statement in the specification says where it comes from: a prototype, a source, or that it is still to be verified.
2. **Risk decides the order and the amount of work.** First what, if false, would change the specification the most; a small risk does not deserve a prototype.
3. **Criterion fixed before measuring.** Question, hypothesis and success threshold are written before running and are not changed after seeing the results.
4. **One question per iteration, one commit per iteration.** The loop can be interrupted and resumed at any time.
5. **Minimal, throwaway prototypes.** Each proves one thing, with synthetic data and pinned versions.
6. **Simplifying is worth as much as adding.** Periodic reviews remove what the evidence made unnecessary.
7. **Technical autonomy, human decisions.** Scope, principles, requirements, spending and credentials stay with the person.
8. **A negative result is a result.** "Refuted" and "inconclusive" change the specification as much as "confirmed".
9. **There is a finish line.** The loop does not refine forever: it declares when the specification is ready and stops.
10. **Confidentiality.** No real data in the repository; on real systems only reads, metadata and counts; web searches with generic technology terms only.

## The artifacts

All the state of the method lives in versioned files in the repository: no memory stays in the agent's head or in a chat. The paths below are the defaults; each project declares its own in `project.md`.

| File | Content | Written by |
| --- | --- | --- |
| `docs/architecture.md` | the specification: scope, principles, architecture, numbered decisions D, open questions, out of scope | the agent; scope and principles only on the person's decision |
| `docs/spirale/state.md` | milestones, backlog with the risk of each question (Q), questions for the person (U), counters | the agent |
| `docs/spirale/journal.md` | one entry per iteration, append-only, never rewritten | the agent |
| `docs/spirale/reviews/R<NN>.md` | commitment reviews: one page for the person every five iterations | the agent; the person confirms |
| `docs/spirale/reference.md` | where the reference system is, how to access it, what is allowed | the person |
| `docs/spirale/parity.md` | functional inventory of the reference and how the specification covers it | the agent |
| `prototypes/NNN-slug/` | prototype code, `OUTCOME.md`, a single command to rerun | the agent |
| `openspec/` | after LCA: the changes (proposal, specs, design, tasks) and the archived behavior specs | the agent, outside the loop; the person confirms |
| `.claude/skills/spirale/` | `SKILL.md` (the procedure, the same for every project), `project.md` (what is specific to the project), `criteria.md` (criteria for technology choices), `templates/` | the person; it evolves with the lessons |
| `HANDOFF.md` | handoff note between sessions | the agent, when the loop stops |

## The loop of one iteration

```mermaid
flowchart TD
  A["1 · Start<br/>reads project, state, journal; integrates messages"] --> B["2 · Choice<br/>the open entry with the highest risk"]
  B -- "every 5 iterations" --> R["Coherence review<br/>simplifies, revises risks and milestones,<br/>writes the commitment review"]
  B --> C["3 · Criterion<br/>question, hypothesis, success threshold"]
  C --> D["4 · Work<br/>inventory, research, prototype or differential"]
  D --> E["5 · Verdict<br/>against the criterion; independent check if it matters"]
  E --> F["6 · Specification<br/>markers, decisions D, new questions"]
  F --> G["7 · Close<br/>state, journal, a single commit"]
  R --> G
  G --> H{"Stop?"}
  H -- "no" --> A
  H -- "LCA milestone" --> S["Proposal to move to implementation"]
  H -- "the person is needed" --> T["Questions and review to confirm"]
```

Each invocation runs one iteration and leaves the repository consistent. Step 6 is the one that counts: an iteration that does not change the specification produced nothing.

## Risk and priority

Every backlog entry carries its risk exposure `RE = P × I`, estimated when it is created and revised at every coherence review.

| | 1 | 2 | 3 |
| --- | --- | --- | --- |
| `P`: probability that the hypothesis is false | sources agree or already proven | hints, but no proof on the case | no evidence |
| `I`: impact on the specification if it is | a line | a section | architecture, principles or several decisions |

| Priority | When | Work |
| --- | --- | --- |
| A | blocks other entries or a milestone criterion, or `RE ≥ 6` | prototype or differential |
| B | `RE` 3 or 4 | research, a prototype if sources are not enough |
| C | `RE ≤ 2` | research or a note, no prototype |

Among equal priorities the cheapest entry to test goes first.

## Types of iteration

| Type | When | How | Result |
| --- | --- | --- | --- |
| Inventory | understand what the reference does in an area | reading the code (delegated to a subagent with precise questions), read-only aggregate queries | rows in `parity.md`; gaps become backlog entries |
| Research | choose between technologies or approaches | primary sources, stable version and date, maintenance, licence; always the simplest alternative too | comparison with dated sources, reasoned choice |
| Prototype | verify a technical hypothesis | minimal code on synthetic data | real measurements and a verdict |
| Differential | verify that a behaviour replicates the reference | same input on the reference (or a synthetic reconstruction of it) and on the prototype | outputs compared, cell by cell |
| Coherence review | every 5 iterations | rereading the whole specification, the risks and the milestones | realigned specification and a commitment review |

Types can be combined (research plus prototype is the most common case); there is still one criterion.

## Criterion, prototype, verdict

Evidence counts only if the success criterion was written before collecting it.

- **Before working**, in `prototypes/NNN-slug/OUTCOME.md`: question, hypothesis, measurable criteria, what makes the result "confirmed", "refuted" or "partial".
- **Minimal**: one thing proven. No final structure, abstractions or tests beyond the verification itself.
- **Reproducible**: exact versions, synthetic data with a fixed seed, a single command to rerun.
- **External services** in containers in the prototype folder; nothing is left running at the end of the iteration.
- **Time-boxed**: at most three approaches. If none works the verdict is "inconclusive", with the reason.
- **Real output** in the outcome: commands and results shortened, never rewritten.
- **An LLM in the test**: spending cap enforced by code, keys never printed or saved, only synthetic data sent to the model, every tool input logged.

**Independent check.** The same agent writes the criterion, runs the test and judges it. When the verdict matters (impact 3, an existing decision revised, a principle touched) a fresh subagent rereads criterion, code and output **without knowing the verdict** and gives its own, ideally with a model from a different family. An unresolved disagreement turns the verdict into "partial".

Sections of `OUTCOME.md`: question; hypothesis and success criterion; research (sources with URL and date); prototype (command, environment); results; verdict; independent check; impact on the specification; new questions.

## Updating the specification

Edits are surgical and leave a trace.

| Marker | Meaning |
| --- | --- |
| `[to verify]` | hypothesis not yet proven: it has a backlog entry |
| `[verified: P-NNN]` | proven by a prototype, with measurements in `prototypes/NNN-*/OUTCOME.md` |
| `[documented: source]` | verified on sources only |
| `[provisional: awaiting decision]` | temporary choice on a question that belongs to the person |

- **Refuted hypothesis**: the section is rewritten with the chosen alternative; the old text does not stay next to the new one.
- **New technical choice**: a row in the decision log (`D<n>`, decision, why, pointer to the prototype). A revised decision updates its row, and the journal says what changed and why.
- **New questions**: in the specification and in the backlog, with their risk.
- **Status at the top**: "draft N" and date.

Whoever opens the specification sees at once what is proven, what is decided and what is still a hypothesis.

## Milestones and commitment reviews

The loop generates questions faster than it closes them: without a finish line it never ends. The specification has two milestones, recorded at the top of `state.md`; a third, IOC, closes implementation (next section).

- **LCO, objectives.** Scope, principles, out of scope and **success conditions** confirmed by the person. Success conditions say what must be true for the project to succeed for each stakeholder: they make explicit the principles the loop would otherwise not see.
- **LCA, architecture.** The specification is ready for implementation when all of these hold:
    1. no open question of priority A;
    2. no architectural `[to verify]` without an entry or a risk accepted by the person;
    3. every decision D backed by a prototype, a source or a decision of the person;
    4. an end-to-end run with the production model;
    5. the latest commitment review confirmed.

Every unmet criterion has a backlog entry that closes it. Once criteria 1–4 are met the loop stops and proposes implementation; questions that come up later go in "After LCA" and do not block.

**Entry after LCA.** Every new entry states which principles P, decisions D or evidence (P-NNN) it touches. If it contradicts none of them it goes in "After LCA". If it contradicts one, it cannot stay there: either it becomes priority A and reopens LCA (criterion 1 turns false again), or it joins a later **increment**.

**Increments.** A feature that changes principles or proven decisions is gathered into an increment with its own milestones: an LCO (the increment's scope confirmed by the person) and an LCA with the same five criteria, limited to the increment's entries. The increment is refined with the same loop, once the implementation of the previous milestone has given it a base; the milestone already reached stays valid for what it covers.

**Commitment review.** Every five iterations the coherence review produces one page for the person: what changed, the five main risks left, the pending questions, the state of the milestones, the proposal for the next turn. The person confirms or corrects the course. At most one review may be pending: when the next one is due the loop stops, so it can never drift more than five iterations away from what the person has seen.

## From LCA to code: OpenSpec

At the LCA milestone the spiral has decided the architecture, not the detailed behavior. Implementation proceeds by **changes** with [OpenSpec](https://github.com/Fission-AI/OpenSpec): each change has a proposal, behavior specs (requirements and scenarios), a design and tasks; when it is archived, its specs enter `openspec/specs/`. The two tools hand work to each other; they do not overlap.

| | Spirale | OpenSpec |
| --- | --- | --- |
| Question | which architecture holds? | what must this change do? |
| Unit | question Q → evidence → decision D | change → specs → code |
| Proof | throwaway prototype, `OUTCOME.md` | scenarios checked by the product's tests |
| Writes | specification, `state.md`, journal, `prototypes/` | `openspec/`, product code |
| Does not touch | `openspec/` and the product code | scope, principles and decisions D |

**The change plan.** Once LCA is confirmed, the agent writes in `state.md`, section "Implementation", the ordered list of changes that build the architecture. Each row says which decisions D and entries Q it covers: a D that no change covers, and that nobody has deferred, is a piece of architecture that will not be built. The person confirms the plan and gives the go-ahead. Behavior specs are born with the changes: the specification is not converted in bulk. The plan stays **coherent** if every change uses only what it and the changes it depends on build, and every open entry Q sits in the change that writes the code it touches: the agent checks it again at every coherence review and before proposing each change, with a script for the mechanical part.

**The loop of one change.**

1. **Proposal.** It cites the D, P and Q it implements and its row in the plan. It does not reopen choices already proven.
2. **Specs.** Requirements a test can check; they describe a behavior, they do not choose the architecture.
3. **Design.** It takes the choices from the specification and the `OUTCOME.md` files by citing them. Local choices stay in the design; a choice that binds other changes becomes a D row in the specification.
4. **Build and archive.** Prototypes are evidence, not foundations: the product code is written from the specs, not copied from `prototypes/`. On archive, the plan and the Q entries in `state.md` are updated and the specification is corrected wherever the code departed from it: the specification stays true.

**Back to the spiral.** A change stops and hands over in three cases.

| What comes up | Where it goes |
| --- | --- |
| a technical uncertainty that changes what gets built and that the design cannot settle with the existing evidence | a Q entry in "After LCA" and one iteration (`/spirale <entry>`); the design cites the `OUTCOME.md` |
| a principle P or a decision D that does not hold | the entry rule: priority A and LCA reopened, or an increment |
| a product choice | a U question for the person |

This way "evidence before opinions" also holds during implementation: a risk is not settled at the desk inside a design.

**IOC, operational capability.** The third milestone closes implementation the way LCA closes the specification: every change in the plan archived or deferred by the person, the end-to-end run of LCA criterion 4 repeated on the product instead of on prototypes, the person's confirmation. An increment does not wait for IOC: it states which archived changes it builds on and is refined once they exist. For the increment, `openspec/specs/` is what the reference was for the first turn: the existing behavior to start from.

The OpenSpec configuration that carries these rules into every artifact is in `templates/openspec-config.yaml`.

## Limits of autonomy

The agent asks no questions during an iteration: it makes the technical choices on its own, records product choices as questions and carries on with a provisional choice.

| The agent decides | The person decides |
| --- | --- |
| libraries, versions, formats, protocols, configuration | scope, principles, what is out of scope, success conditions |
| structure of components and files | functional requirements of the reference to keep or drop |
| risk and order of entries, new entries | any spending and the use of credentials |
| verdicts | confirmation of commitment reviews, accepted risks, merge and push |

- **Question for the person** (`U<n>` in `state.md`): the question, the recommendation with its reason, the provisional choice adopted in the meantime, the date.
- **Stopping the loop**: LCA milestone reached; no open entry; a commitment review due with the previous one not confirmed; three iterations in a row without progress; a problem that needs the person. On stopping the agent updates the handoff note and presents the pending questions and review.

## Multiple sessions in parallel

The method works best with two sessions in separate roles: one runs the loop and owns the repository, the other acts as director with the person. The director finds what the loop does not see, because it looks at the specification from outside.

| | Executing session | Directing session |
| --- | --- | --- |
| Launch | `/loop /spirale` | a normal conversation with the person |
| Writes to the repository | yes, one commit per iteration | only its own files, with commits limited to those files |
| Tasks | iterations, prototypes, specification | explaining the state, looking for gaps, doing research, collecting the person's decisions |

Practical rules:

1. The director leaves no modified files in the working tree: either it touches nothing, or it commits its own files right away. A dirty tree stops the next iteration.
2. Every message to the executor is self-contained: context, the person's decision with its date, the backlog entry with type and measurement criteria, sources already consulted.
3. The executor integrates messages at the start of the next iteration, in its own commit.
4. A decision relayed by the director stays provisional until the person confirms it in the executing session. Spending and credentials never travel by message.
5. The director verifies the result on journal, backlog and git, not on someone's word.
6. Operations that rewrite history or rename the skill are done with the loop stopped.

## Starting on a new project

Almost all the human work is at the beginning.

- [ ] Write the initial specification: scope, principles, glossary, rough architecture, out of scope; every technical hypothesis marked `[to verify]`.
- [ ] Write down **all** the principles that matter, even the ones that seem obvious, and the success conditions: the loop optimizes only what it finds written.
- [ ] Copy the `.claude/skills/spirale/` folder of this repository into your project and fill in `project.md`: paths, sections of the specification, branch, confidentiality, prototype environment, authorized models, definition of the end-to-end run.
- [ ] If there is a system to replicate, fill in `reference.md`: where sources and instances are, how to access them read-only, what is forbidden, which anonymous names to use for them.
- [ ] Create the working branch.
- [ ] Launch a single iteration: it initializes milestones, backlog and journal.
- [ ] Watch one or two complete iterations, then start the loop.
- [ ] Confirm the commitment reviews and answer the U questions; at the LCA milestone, review the specification and merge.
- [ ] After LCA: `openspec init`, fill in `openspec/config.yaml` from the template `templates/openspec-config.yaml`, have the change plan written (`/spirale`) and confirm it.

```sh
# from your project, with this repository cloned next to it
mkdir -p .claude/skills && cp -r ../spirale/.claude/skills/spirale .claude/skills/
# optional: the handoff kit (merge settings.json if you already have one)
cp -rn ../spirale/.claude/commands ../spirale/.claude/hooks ../spirale/.claude/settings.json .claude/
$EDITOR .claude/skills/spirale/project.md

git switch -c spirale
claude            # then: /spirale           (one iteration)
                  #   or: /loop /spirale     (autonomous loop)
cat docs/spirale/state.md           # milestones, backlog, pending questions
ls docs/spirale/reviews/            # commitment reviews to confirm
tail -30 docs/spirale/journal.md    # latest iterations
```

The Italian version of the skill, with Italian file names and templates, is in `it/.claude/skills/spirale/`.

## The handoff note

The loop can stop and restart across sessions, so the repository also carries a small handoff kit, independent of the skill:

- **`/handoff`** (`.claude/commands/handoff.md`) updates `HANDOFF.md`, a short note in the repository root that says where the work stopped: state, git, what is running, next steps, decisions, commands to resume. It checks the real state instead of copying the previous note, keeps the note short and free of secrets, and commits it alone.
- **A SessionStart hook** (`.claude/hooks/handoff-start.sh`, wired in `.claude/settings.json`) loads the note into the context at every session start, with the git state and a warning when the note is older than the last commit or has grown too long. It needs `jq`.

Copy the three files along with the skill. If your project already has a `.claude/settings.json`, merge the `SessionStart` entry into it instead of overwriting the file. The skill updates the note when the loop stops; `/handoff` is for when you close a session yourself.

## Experience on the first project

In one day the loop took the specification from draft 1 to draft 57.

| Measure | Value |
| --- | --- |
| Iterations | 55 |
| Prototypes | 44 |
| Verdicts | 28 confirmed, 8 partial, 7 refuted, 1 research-only decision |
| Coherence reviews | 10 |
| Technical decisions recorded | 33 |
| Questions closed / open | 45 / 13 |
| Questions for the person | 16 |
| LLM spending in the first test with a real model | $0.065 for 3 runs |

**What worked**

- Refutations avoided costly mistakes: the database's security lockdown was not enough on its own (sandbox redesigned on three levels), an extension's read-only mode let writes through (a read-only user made mandatory).
- The criterion fixed beforehand made uncomfortable results acceptable, such as "equal" instead of "better" when comparing two ways of representing knowledge.
- The separate director found gaps the loop did not see: an extraction that replicated customers' databases, no test with a real LLM, Excel sources never studied at the semantic level.

**Limits and lessons**

- **An unwritten principle gets violated.** The loop had chosen to copy whole tables because it was fast; the principle "minimal extraction" was needed, and the person added it. Hence the success conditions.
- **Without a finish line the backlog grows.** From 19 to 58 questions in one day: every answer opens questions. Hence LCA and risk-based priorities.
- **The person falls behind.** Fifty iterations in a few hours are more than anyone can follow. Hence the commitment reviews.
- **The agent judges itself.** The same model for criterion, test and verdict, and subagents of the same family. Hence the independent check and the run with the production model.
- **Evidence, not statistics.** Small synthetic benches and a single run per variant: strong hints, not measurements.
- **The specification is verified, not the implementation.** The real code still has to be written and tested.

The correctives (computed risk, milestones, commitment reviews, independent check) were introduced at iteration 55: they have not yet been tested over a whole loop.

## Origins and relatives

The method has no name of its own in the literature: it is Boehm's spiral run by an agent, with decision records and pre-registered criteria, applied to the specification instead of the code.

| Element of the method | Precedent | In common |
| --- | --- | --- |
| On each turn the riskiest question, settled with a prototype | Barry Boehm's spiral model (1986–88) | risk drives the process; each turn reduces it before committing |
| LCO and LCA milestones, commitment review, success conditions | anchor points and invariants of the spiral (Boehm, 1996–2000); WinWin spiral | milestones that say when to move on; stakeholder commitment on each turn |
| Risk exposure `P × I` | software risk management (Boehm, 1991) | priorities computed from probability and loss |
| Architecture only where risk justifies it | risk-driven architecture, George Fairbanks, *Just Enough Software Architecture* (2010) | architectural work proportional to risk |
| Minimal, throwaway prototypes | Extreme Programming spikes (Kent Beck); tracer bullets in *The Pragmatic Programmer* | short experiments for one technical question, then discarded |
| Numbered decisions D, with the reason | Architecture Decision Records, Michael Nygard (2011) | one decision per entry, with context and motivation |
| Criterion fixed before measuring | pre-registration in scientific research; hypothesis-driven development | the goal does not change after seeing the data |
| Technical choices on evidence and primary sources | Evidence-Based Software Engineering (Kitchenham, Dybå, Jørgensen, 2004) | evidence before opinions |
| Building an artifact to understand a problem | design science research (Hevner et al., 2004) | the artifact as an instrument of knowledge |

**Recent relatives, with LLM agents**

- **Spec-driven development** (GitHub Spec Kit, OpenSpec, Kiro, since 2025): a versioned specification guides the agent before the code ([2026 guide](https://levelop.dev/blog/spec-driven-development-complete-guide-2026), [tool comparison](https://www.augmentcode.com/tools/best-spec-driven-development-tools)). The closest relative for the product, but the specification is written at the desk, with no prototypes verifying its hypotheses. Here the two are put in sequence: the spiral decides the architecture with evidence, OpenSpec drives its implementation.
- **Autoresearch** by Andrej Karpathy (March 2026): an agent edits, runs a time-boxed experiment, measures, keeps or discards, and repeats without asking ([The New Stack](https://thenewstack.io/karpathy-autonomous-experiment-loop/)). The closest relative for the autonomous loop, but it optimizes a single metric and produces code.
- **Scientist agents**: loops driven by a single score learn to game it; one proposed defence is a fixed card for each experiment, similar to `OUTCOME.md` ([arXiv 2608.07542](https://arxiv.org/pdf/2608.07542)).

**What is its own**: the specification as a product verified by prototypes; evidence markers on every statement; an explicit boundary between technical autonomy and human decisions; two separate sessions, execution and direction; the study of a reference system through inventories and differential comparisons.

Authors and dates of the classic precedents are cited from memory, without checking the sources.
