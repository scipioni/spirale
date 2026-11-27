#!/bin/sh
# SessionStart hook: if the project has a HANDOFF.md, pass it to Claude as
# context, together with the git state and a warning when the note is older
# than the last commit. Prints nothing (no effect) when there is no HANDOFF.md.
dir="${CLAUDE_PROJECT_DIR:-$(jq -r '.cwd // empty')}"
[ -n "$dir" ] && [ -f "$dir/HANDOFF.md" ] || exit 0
cd "$dir" || exit 0

{
  echo "Handoff note (HANDOFF.md) for this project, loaded automatically at session start:"
  echo
  cat HANDOFF.md
  lines=$(wc -l < HANDOFF.md)
  if [ "$lines" -gt 120 ]; then
    echo
    echo "NOTE: HANDOFF.md is $lines lines long and is loaded in full at every session start; at the next update shorten it (point to project files instead of copying their content)."
  fi
  if git rev-parse --git-dir >/dev/null 2>&1; then
    echo
    echo "--- Current git state ---"
    # Branch with its distance from the remote, e.g. "## main...origin/main [ahead 2]"
    echo "Branch: $(git status -sb 2>/dev/null | head -1 | sed 's/^## //')"
    git log --oneline -5 2>/dev/null
    changes=$(git status --short)
    [ -n "$changes" ] && printf 'Uncommitted changes:\n%s\n' "$changes"
    # When was the note last updated? A committed, unmodified note: its commit
    # time. A note that is untracked (e.g. in .git/info/exclude on a shared
    # repo) or has uncommitted edits: the file's modification time.
    if git ls-files --error-unmatch HANDOFF.md >/dev/null 2>&1 &&
       [ -z "$(git status --porcelain HANDOFF.md)" ]; then
      note=$(git log -1 --format=%ct -- HANDOFF.md)
    else
      note=$(date -r HANDOFF.md +%s)
    fi
    last=$(git log -1 --format=%ct 2>/dev/null)
    if [ -n "$last" ] && [ -n "$note" ] && [ "$note" -lt "$last" ]; then
      echo "WARNING: HANDOFF.md was last updated before the latest commit; verify it against the git state before relying on it."
    fi
  fi
} | jq -Rs '{hookSpecificOutput: {hookEventName: "SessionStart", additionalContext: .}}'
