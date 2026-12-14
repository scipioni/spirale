# Journal of the spiral

One entry per iteration or per event, appended. Earlier entries are never
rewritten. An event does not increment the iteration counter. An entry is a
few lines, within 1,500 characters: the detail of a run stays in
`OUTCOME.md`, that of a change in its archived design, and the entry points
to them. This file keeps the last entries; the older ones are in
`journal/YYYY-MM.md`, moved there unchanged by `archive-journal.py` at every
coherence review, and are looked up by ID, never read whole.

<!-- Format:
## YYYY-MM-DD · iteration N · P-NNN <question>
- Type / verdict:
- Specification: <section → change>, one line each
- Delegations: <task → tier: used | corrected | redone>, if any
- Suggested next entry:

Event (user decision, confirmation of a review, archiving of a change,
correction of the plan). The labels are fixed: the check script counts the
changes archived from the title "change N `name` archived":
## YYYY-MM-DD · event · <what: U-n decided, R<NN> confirmed, change N `name` archived, plan corrected>
- Touches: <P, D, runs>
- Updated: <D, U, plan, specification with its marker>, one line each
- Provisional choices implemented: <U-n still open whose provisional choices the change built>, for an archived change
- Entries closed by a note: <Q-n: why>, if any
-->
