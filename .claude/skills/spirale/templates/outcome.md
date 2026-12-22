# P-NNN — <question>

- **Date**: YYYY-MM-DD
- **Type**: inventory | research | prototype | differential
- **Status**: <only if the criterion is committed before the run (the change of the run): "in progress", and the check script postpones results, verdict and check to the closing; on closing the line is removed>
- **Backlog entry / section of the specification**: <pointer>

## Question

<one sentence>

## Hypothesis and success criterion

<written BEFORE running; not changed afterwards. An ambiguous point counts
in its strictest reading.>

- Hypothesis:
- Calibration data: <what is used to estimate; for a generated bench, the seed>
- Validation data: <what is used to check; a check on calibration data is
  marked "in-sample" and does not count for the milestones; for a generated
  bench, a seed never used to calibrate nor already read as validation (seed
  register, `seeds.md`)>
- Cases and examiner: <the validation cases are tasks never used to
  calibrate, or "same cases, new data"; what judges (expected values,
  simulated person, judging script) is the same as in calibration, or what
  changes and which repetition uses the original>
- Repetitions: <for a non-deterministic measure: runs per variant and the
  spread with the code unchanged, and how the trace shows a fix fired;
  otherwise "one, deterministic measure">
- Guarantees on the bench: <those of the product the measurement touches
  and the bench triggers; those not triggered go in the "Scope" line>
- Bench pilot: <if the run measures on a bench: what ran on throwaway data
  before the criterion was final, which control failed as it must, the spread
  of two equal runs for a measure of time or load, what was corrected;
  otherwise "not required">
- Criterion review: <for runs that count for a milestone or a success
  condition and for entries of priority A or with impact 3, done before running
  by a fresh subagent: what would make the criterion pass wrongly, what was
  fixed; otherwise "not required">
- Criterion test: <if it comes from a user success condition: result on the
  reference source (passes) and on a plainly wrong model (fails); otherwise
  "not required">

| Point | Threshold | Result |
|---|---|---|
| 1 | <measure and value that meets it> | yes \| no |

## Research

| Option | Version (release date) | Licence | Pros | Cons |
|---|---|---|---|---|

Sources (URL, accessed YYYY-MM-DD):

-

## Prototype

Run: `<single command>`

Written and run by: main agent | subagent, <model>

Environment: <OS, language, exact dependency versions, container images>

## Results

```
<real output, shortened but not rewritten>
```

## Verdict

- Verdict before the check: <written before launching the reviewer; "—" if the check is not required>
- Criterion reinterpreted: no | yes, how <caps the verdict at `partial`>
- Failed points: <for each, the Q entry or the risk accepted by the user>
- Scope: `full` | limited: <what the verdict does not prove and the Q entry that closes it; for a milestone or a success condition the verdict counts as `partial`>
- Verdict: `confirmed` (every point yes) | `refuted` | `partial` | `inconclusive` — <reason in one sentence>

## Independent check

<mandatory for entries with impact 3, verdicts that revise an existing decision
D or found a one-way one, results that touch a principle, "refuted" verdicts, verdicts that open an
A entry or move a change in the plan; otherwise "not required">

- Reviewer: <subagent, model; for impact 3 a human or a model from a different family, if `project.md` names one>; received OUTCOME up to "Results" with the result column empty, code, output
- Reviewer's verdict: <…> — agrees | disagrees
- Counting flaws (a wrong number, a script that checks less than it claims) and what was fixed:
- Scope flaws (case not tested, check that cannot fail, calibration data or cases used as validation, changed examiner): measurement repeated, or "Scope" line and Q entry:

## Impact on the specification

- §<n>: <change>
- Decision log: D<n> <decision>

## New questions

-
