# P-NNN — <question>

- **Date**: YYYY-MM-DD
- **Type**: inventory | research | prototype | differential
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
  bench, a seed never used to calibrate>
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

Environment: <OS, language, exact dependency versions, container images>

## Results

```
<real output, shortened but not rewritten>
```

## Verdict

- Verdict before the check: <written before launching the reviewer; "—" if the check is not required>
- Criterion reinterpreted: no | yes, how <caps the verdict at `partial`>
- Failed points: <for each, the Q entry or the risk accepted by the user>
- Verdict: `confirmed` (every point yes) | `refuted` | `partial` | `inconclusive` — <reason in one sentence>

## Independent check

<mandatory for entries with I = 3, verdicts that revise an existing decision
D, results that touch a principle, "refuted" verdicts, verdicts that open an
A entry or move a change in the plan; otherwise "not required">

- Reviewer: <subagent, model; for I = 3 a human or a model from a different family, if `project.md` names one>; received OUTCOME up to "Results" with the result column empty, code, output
- Reviewer's verdict: <…> — agrees | disagrees
- Flaws found (case not tested, check that cannot fail, calibration data used as validation) and what changed:

## Impact on the specification

- §<n>: <change>
- Decision log: D<n> <decision>

## New questions

-
