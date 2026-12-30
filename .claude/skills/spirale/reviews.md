# Spirale: coherence review and commitment review

Part of the procedure of `SKILL.md`. Read it when the iteration is a
coherence review and when the user confirms a commitment review.

At the cadence of step 1 of `SKILL.md`, instead of a question:

1. **Coherence**: reread the whole specification, remove components the
   evidence made unnecessary, reconcile contradictions, realign decisions and
    open questions, with the check script. Simplifying is worth as much as
    adding. After LCA the specification stays architecture: what the
    archived behavior specs (`openspec/specs/`) already define leaves the
    specification, unless it is a decision or a constraint between changes;
    the pointer to the spec stays. The files a new session reads first (the
    project's instructions, the handoff note) must tell the same state:
    realign them, or list in the commitment review what is not yours to
    edit. The reading can be delegated to a reviewer (`delegation.md`); a
    read-only one hands its fixes over as a patch, which you apply and
    verify with the check script.
2. **Change plan** (after LCA): check again that the plan is coherent
   (`after-lca.md`);
   fix dependencies and entry assignments and note in the journal what
   changed.
3. **Risk**: revise `Prob.`, `Imp.` and the priorities of open entries.
   Move closed entries and decided questions to `state-archive.md`; if
   the script still warns (its threshold counts only what can be shortened,
   not the rows of open entries, of open questions and of changes not yet
   archived), shorten what is history (rows of archived changes, milestones
   reached), not the text of an open entry. An open C entry without a gate,
   first cited before the last three commitment reviews (`--context` gives
   the date), does not stay as it is: close it with a note, defer it with
   the reason (status `deferred`, in the archive) or write in its row what
   it waits for. A backlog nobody will take is still read at every start.
   Move the older journal entries
   to the month files with `templates/archive-journal.py`, which leaves the
   last five in `journal.md` and changes no entry, then rerun the check
   script: the counters are read on all the files.
4. **Milestones**: reassess LCO and the LCA criteria; every unmet criterion
   has an entry or a U question.
5. **Commitment review**: write `reviews/R<NN>.md` (template in
   `templates/review.md`), one page for the user, with the one-way
   decisions taken since the previous one (`criteria.md`), to confirm, and
   with the measures (lines
   and bytes of the specification and of `state.md` against the previous
   review, bytes of `journal.md`; independent checks: how many in agreement, how many with
   counting flaws, how many with scope limits; criterion reviews: how many
   fixed the criterion before the run; delegations per task and tier: how
   many used, corrected, redone; flaws found late: entries opened by a run
   on what an earlier run or change had passed, with the days in between
   and whether the bench was the cause; sessions since the previous review,
   with `templates/session-cost.py --from <date>` where the harness keeps
   transcripts: requests, tokens read, share and average of the subagents, their
   steps and the share of the delegations over 200 steps).
   In `state.md` the line
   "Last confirmed commitment review" is updated by the user, or by you when
   they confirm in this session.

At most one commitment review stays pending. If it is time to write a new one
and the previous one is not confirmed: if that one has open U questions, is
the "LCA proposal" or proposes a change of course, **do not write it**, stop
the loop and ask for confirmation; otherwise the new one **replaces** it and
carries over its changes, only once (if the replacement is pending too, stop
the loop). Silence confirms nothing: the choices stay provisional. A pending
review does not stop normal iterations.

A commitment review speaks of the state it was written in. If the user
confirms it after changes were archived or decisions or questions appeared
in the meantime, first add "Updated on <date>" at the top of the page with
the list of what changed: the confirmation holds for the updated page.
