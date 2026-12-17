# R<NN> — Commitment review (YYYY-MM-DD, specification draft N)

One page for the user. To confirm: write in `state.md`
"Last confirmed commitment review: R<NN>". If it replaces a pending review
that was not confirmed, write here "Replaces R<NN>" and start from that one
in "What changed". If, since it was written, changes were archived or
decisions or questions appeared, before asking for confirmation add at the
top "Updated on YYYY-MM-DD" with the list of what changed.

## What changed (iterations N–M)

- <one line per change that matters, with P-NNN and D<n>>

## One-way decisions to confirm

Decisions marked `[one-way: …]` since the previous review (`criteria.md`):
the user confirms them with this review. "None" if there are none.

| D | Decision | What undoing it costs | Evidence |
|---|---|---|---|

## Main risks

The top 5 open entries by risk exposure.

| Entry | RE | Why it matters |
|---|---|---|

## Pending questions

- **U<n>**: <question> — recommendation: <…>
- **U<n>**, risk to accept: <risk, what it touches, why the evidence is
  missing>. It goes in "Accepted risks" of `state.md` only after the answer.

## Milestones

| Milestone | Status |
|---|---|
| LCO | |
| LCA 1 | |
| LCA 2 | |
| LCA 3 | |
| LCA 4 | |
| LCA 5 | |
| IOC | |
| Accepted risks | <how many and which criteria they touch; details in `state.md`> |

## Measures

| What | At the previous review | Now |
|---|---|---|
| Specification: lines, bytes | | |
| `state.md`: lines, bytes | | |
| Independent checks: in agreement, with counting flaws, with scope limits | | |
| Criterion reviews: done, with the criterion fixed before the run | | |
| Delegations, per task and tier: used, corrected, redone | | |
| Flaws found late (an earlier run or change had passed them): how many, days in between, with the bench as the cause | | |
| Sessions since the previous review (`session-cost.py`): requests, tokens read, subagent share, steps per subagent (median, the longest), share of the delegations over 200 steps | | |
| Success conditions: measured, with an accepted risk, uncovered | | |

## Proposal for the next turn

1. <entries in the proposed order and which LCA criterion they bring closer>
