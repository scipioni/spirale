# State of the spiral

- Iterations run: 0
- Consecutive iterations without progress: 0
- Last prototype: —
- Last coherence review: —
- Next coherence review: after iteration 5 or, after LCA, at the fifth
  change archived since the last one, if that comes first
- Changes archived since the last coherence review: 0 (the archiving event
  adds one to it, the coherence review resets it; at the fifth the review
  is due)
- Last confirmed commitment review: —

## Milestones

| Milestone | Criterion | Status |
|---|---|---|
| LCO | scope, principles, out of scope and success conditions confirmed by the user | open |
| LCA 1 | no open question of priority A (after LCA: none among the entries of the LCA perimeter; A entries born later have their gate) | — |
| LCA 2 | no [to verify] in the architecture sections without an entry or an accepted risk | — |
| LCA 3 | every decision D backed by a prototype, a source or a user decision; a D born in a change, by the tests of the archived change | — |
| LCA 4 | end-to-end run with the production model, on the bench declared in `project.md` (cases, runs per model, admission threshold, data or seeds for calibration and validation; a smaller bench is an accepted risk), `confirmed` with full scope, or `partial` with the failed points among the accepted risks; a check on data not used for calibration or a real-world run, or else an accepted risk | — |
| LCA 5 | latest commitment review confirmed | — |
| IOC | every change in the plan archived or deferred by the user; no open A entry or an accepted risk; end-to-end run repeated on the product with the same bench and the same threshold; every success condition (CS-n) measured on the product or an accepted risk; the user's confirmation | — |

## Backlog

Statuses: `open`, `in progress`, `closed`, `blocked`, `unresolved`, `deferred`.
`RE = Prob. × Imp.` (`Prob.` probability that the hypothesis is false,
`Imp.` impact on the specification, both from 1 to 3). Priority: A if it
blocks other entries or an LCA criterion, or `RE ≥ 6`; B if `RE` is 3–4; C
if `RE ≤ 2`. Types: `inv`, `res`, `pro`, `dif`, joined by `+` (`SKILL.md`,
Notation).
A row gives the question, what it touches and its gate; on closing, the
result is one sentence pointing to `OUTCOME.md`: the history of the entry
stays in the journal. At every coherence review, and after LCA at every archived
change, closed entries and decided questions move to `state-archive.md`, with
the same tables. The check script's threshold counts only what can be
shortened: history, closed entries, decided questions and the surrounding
text, not the rows of open entries, of open questions and of changes not
yet archived. Over the threshold, what is history gets shorter (the row of
an archived change keeps name, what it covers, dependencies and status; a
milestone reached keeps date and pointer; the full text goes to the
archive), never the text of an open entry.

| # | Question | Type | Prob. | Imp. | RE | Pri. | Depends on | Status | Result |
|---|---|---|---|---|---|---|---|---|---|

## Implementation

After LCA: the plan of OpenSpec changes (`openspec/changes/`), in dependency
order. Every decision D is in at least one change or is deferred with the
reason; every success condition sits in the change that measures it on the
product, or is an accepted risk. The change that carries the run of a
milestone contains only the run. Statuses: `to do`, `in progress`, `archived`, `deferred`.

| # | Change | Covers (D, Q, CS) | Depends on | Status |
|---|---|---|---|---|

## Long measures

Measures of an hour or more, kept out of the changes (`after-lca.md`, "Long
measures"): run one at a time when the machine is free, before the milestone
that depends on them. The row is removed when its Q entry is closed.

| Measure | Command | Duration | Closes | By when | Status |
|---|---|---|---|---|---|

## After LCA

Questions that came up after the LCA milestone: they do not block
implementation. Every entry states which P, D or evidence it touches
("Touches: …"); those that contradict one go in an increment, with its own
milestones at the top. Every A or B entry says in its text before which
change it must close ("Before change N").

| # | Question | Type | Pri. | Status |
|---|---|---|---|---|

## Polish

After LCA: flaws and leftovers that touch no guarantee, number, data or
security and block no change or milestone run (text and form of outputs,
counting leftovers of a bench, cleanups; the experience of use goes in the
light mode's list). Done in one block at the end of the increment, before
its run or commitment review (`after-lca.md`, "Polish at the end").

| # | Polish | Found in | Status |
|---|---|---|---|

## Increment <name>

Only when needed: entries that touch the bases of LCA, with the milestones
"LCO <name>", "LCA <name>" and "IOC <name>" added to the milestone table.
Every criterion has its entry or U question from the start, the end-to-end
run included; until its LCA, the entries cite the success conditions they
carry.

| # | Question | Type | Pri. | Status |
|---|---|---|---|---|

## Questions for the user

Product decisions or requirements the loop does not take on its own. Each
with a recommendation and the provisional choice adopted in the meantime.

| # | Question | Recommendation | Provisional choice | Since |
|---|---|---|---|---|

## Accepted risks

Risks the user accepted in place of evidence (LCA criteria 2 and 4). The row
is written only after the user's answer: citing the risk in a review is not
enough.

| Risk | Touches | Accepted by the user on |
|---|---|---|
