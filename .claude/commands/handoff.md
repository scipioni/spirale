---
description: Update the handoff note (HANDOFF.md) before closing the session
argument-hint: "[notes to add, e.g. 'waiting for the supplier's reply']"
allowed-tools: Bash(git status:*), Bash(git log:*), Bash(git diff:*), Bash(git branch:*), Bash(git stash list:*), Bash(git worktree list:*), Bash(git remote:*), Bash(git ls-files:*), Bash(git check-ignore:*), Bash(docker ps:*), Bash(podman ps:*)
---

I am closing the session on this project. Update the handoff note
`HANDOFF.md` in the repository root: it tells whoever resumes, person or
agent, where the work stopped. Write it in the language the project uses.

Current state of the repository:

- Branch and distance from the remote: !`git status -sb 2>/dev/null | head -1 || true`
- Latest commits: !`git log --oneline -8 2>/dev/null || true`
- Uncommitted changes: !`git status --short 2>/dev/null || true`
- Unmerged / unpushed branches: !`git branch -vv 2>/dev/null || true`
- Stashes: !`git stash list 2>/dev/null || true`
- Worktrees: !`git worktree list 2>/dev/null || true`
- Remotes: !`git remote -v 2>/dev/null || true`
- Running Podman containers: !`podman ps --format '{{.Names}} ({{.Status}})' 2>/dev/null || true`
- Running Docker containers: !`docker ps --format '{{.Names}} ({{.Status}})' 2>/dev/null || true`

Notes from the user to include: $ARGUMENTS

Fixed structure of the note:

1. State as of <absolute date>: goal, done, not yet done or tested
2. Git: branch, what is not merged or pushed
3. Running: services, containers, processes left active
4. Local unversioned files with placeholders or secrets to sort out
5. Next steps, in order, the first one concrete and immediate
6. Decisions taken, with the reason
7. Open external problems (upstream issues, things awaited)
8. Commands to resume

Procedure:

1. If `HANDOFF.md` does not exist, first ask whether to commit it or keep it
   out of git (`echo HANDOFF.md >> .git/info/exclude`, suited to team
   repositories), then create it.
2. Reconstruct what happened in this session: the conversation, the commits
   and the changes above. Check the real state of what the note says is
   "running" (containers, services, background processes, `/loop` cycles)
   instead of copying it from the previous version.
3. If other sessions are working on the same project (check with
   `ListAgents`, if available), the note is shared: reread it from disk
   before writing, integrate instead of overwriting, and note which session
   has what in progress. Do not declare another session's work "stopped" or
   "finished" without verifying it.
4. Update the note with the fixed structure and today's date. Remove what is
   no longer true, do not just add. Say what is verified and what is not; no
   optimistic states.
5. Keep it short: it is loaded in full at every session start. Aim for fewer
   than 80 lines; for details already in the repository (backlog, journals,
   specifications, decision log) give the file path, not a copy. The history
   of past sessions is not needed: the state now is.
6. No secrets or confidential data in the note: no keys, passwords or tokens
   (only where they are kept) and, if the repository has a remote, no real
   names of customers, hosts or internal IPs that the project keeps
   anonymous.
7. If information only the user knows is missing (next step, decisions,
   external waits) and cannot be inferred from the session, ask for it in a
   single grouped question, not one at a time.
8. Briefly show what changed in the note (main points, not the whole file).
9. If the note is versioned, commit it alone, with a commit limited to
   `HANDOFF.md` and a message like "Update handoff note". If the last commit
   is already an update of the note alone and has not been pushed, use
   `git commit --amend` instead of adding another. Do not commit other
   pending changes without asking, and do not push: report pending changes
   and unpushed commits in the note and in your reply.
10. Close with one line: the next step to resume from.
