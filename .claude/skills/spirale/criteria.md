# Criteria for technology choices

Goal: the **simplest solution that holds**, with **current, maintained**
technology. When in doubt, simplicity wins. Adapt this file to the project.

## Filters (they rule an option out)

- Licence that is not open source or is incompatible with how the project is
  distributed (prefer MIT, Apache-2.0, BSD, MPL; watch out for SSPL, BSL, AGPL
  in embedded components).
- Unmaintained project: no release in the last 12 months or critical issues
  ignored.
- Requires a third-party service that cannot be self-hosted.
- Conflicts with a principle of the specification.

## Order of preference (for equal results)

1. **No new component**: solve it with what the specification already uses.
2. **Declarative before code**: SQL or schema-validated configuration before
   a programming language.
3. **Library before service**: one less process to install and watch.
4. **Open standards**: Parquet, Arrow, SQL, OpenTelemetry, MCP, OCI.
5. **Modern ecosystem** of the project's language: current stable version,
   typing, the standard tooling of the day.
6. **Adequate maturity**: prefer the latest stable version; a young technology
   is allowed if the prototype proves it on the real case and the mature
   alternative costs much more complexity. Note the risk.

## How to decide

1. At most 3 candidates, always including "add nothing" when it makes sense.
2. A table: simplicity (components, lines of configuration), coverage of the
   requirement, maturity, maintenance, licence, lock-in risk.
3. If the difference between the top two depends on undocumented behaviour,
   **test it with a prototype** instead of choosing on paper.
4. Write the decision in one sentence with the reason and what would make you
   revisit it.

## Warning signs

- The solution needs more explanation than the problem it solves.
- An orchestrator, a queue or a cluster is needed for a one-process problem.
- An abstraction is added "for the future" with no case in the test bench.
