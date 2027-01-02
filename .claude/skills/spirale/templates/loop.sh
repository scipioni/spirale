#!/bin/sh
# The outer loop of the spirale skill: one iteration per session, until a reason to stop. Every iteration starts
# from an empty context and rereads only the files: a long session rereads at every request all it has already
# done. opencode and pi have no loop of their own; with Claude Code this is the default, /loop /spirale only for a few iterations to watch. Run it from
# the project root:
#
#     sh ~/.claude/skills/spirale/templates/loop.sh [max iterations, default 20]
#
# It stops when check.py --context exits with 3 (the files show a reason to stop: its "STOP:" line) or fails, when an
# iteration ends its answer with a line "STOP: <reason>" (a reason only the agent can judge), when an iteration
# fails, or after the maximum. Environment: SPIRALE_AGENT, claude (default, runs claude -p), opencode (runs
# opencode run) or pi (runs pi -p); CHECK_ARGS, the options of check.py for this project (project.md, "Check script"); CLAUDE_ARGS,
# OPENCODE_ARGS or PI_ARGS, the agent's options (model, permissions: with nobody in front of it, permissions are
# given here or in the project's settings; pi asks for none, and --approve makes it load the project's .pi/).
set -u
max=${1:-20}
skill=$(dirname "$0")/..   # in the project or among the user's skills
log=${TMPDIR:-/tmp}/spirale-loop.$$
case ${SPIRALE_AGENT:-claude} in
  claude|opencode|pi) ;;
  *) echo "SPIRALE_AGENT must be claude, opencode or pi"; exit 2 ;;
esac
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
  if [ "$code" -ne 0 ]; then
    cat "$log"
    echo "the check script failed (exit $code): loop stopped, no iteration starts on files it could not read"
    rm -f "$log"
    exit 1
  fi
  # shellcheck disable=SC2086
  {
    if [ "${SPIRALE_AGENT:-claude}" = opencode ]; then
      opencode run ${OPENCODE_ARGS:-} "Load the spirale skill and run one iteration."
    elif [ "${SPIRALE_AGENT:-claude}" = pi ]; then
      pi -p --approve ${PI_ARGS:-} "Load the spirale skill and run one iteration." < /dev/null
    else
      claude -p ${CLAUDE_ARGS:-} "Load the spirale skill and run one iteration."
    fi
    echo $? > "$log.exit"
  } | tee "$log"
  result=$(cat "$log.exit")
  rm -f "$log.exit"
  if [ "$result" -ne 0 ]; then
    echo "the iteration failed (exit $result): loop stopped"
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
