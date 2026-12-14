#!/bin/sh
# The loop of the spirale skill for opencode, which has no loop of its own: one iteration per session
# (opencode run), until a reason to stop. Run it from the project root:
#
#     sh .claude/skills/spirale/templates/opencode/loop.sh [max iterations, default 20]
#
# It stops when check.py --context exits with 3 (the files show a reason to stop: its "STOP:" line), when an
# iteration ends its answer with a line "STOP: <reason>" (a reason only the agent can judge), when an iteration
# fails, or after the maximum. Environment: CHECK_ARGS, the options of check.py for this project (project.md,
# "Check script"); OPENCODE_ARGS, the options of opencode run (model, agent, permissions).
set -u
max=${1:-20}
skill=.claude/skills/spirale
log=${TMPDIR:-/tmp}/spirale-loop.$$
n=0
while [ "$n" -lt "$max" ]; do
  # shellcheck disable=SC2086
  python3 "$skill/templates/check.py" --context ${CHECK_ARGS:-} > "$log" 2>&1
  code=$?
  if [ "$code" -eq 3 ]; then
    grep '^STOP:' "$log"
    rm -f "$log"
    exit 0
  fi
  # shellcheck disable=SC2086
  { opencode run ${OPENCODE_ARGS:-} "Load the spirale skill and run one iteration."; echo $? > "$log.exit"; } | tee "$log"
  status=$(cat "$log.exit")
  rm -f "$log.exit"
  if [ "$status" -ne 0 ]; then
    echo "the iteration failed (exit $status): loop stopped"
    rm -f "$log"
    exit 1
  fi
  if grep -q '^STOP:' "$log"; then
    rm -f "$log"
    exit 0
  fi
  n=$((n + 1))
done
rm -f "$log"
echo "$max iterations run: loop stopped"
