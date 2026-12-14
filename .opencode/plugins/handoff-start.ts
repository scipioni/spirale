// Loads HANDOFF.md at the start of every opencode session, as the SessionStart hook does in Claude Code: it runs
// the same script (.claude/hooks/handoff-start.sh, which needs jq) and adds its text to the system prompt. Subagent
// sessions do not get it. Plugin API of opencode 1.x (hooks returned by the function; the V2 runner ignores them).
import type { Plugin } from "@opencode-ai/plugin"

export const HandoffStart: Plugin = async ({ $, client, directory }) => {
  const notes = new Map<string, string>() // one reading per session: the note and git as they were when it started
  return {
    "experimental.chat.system.transform": async (input, output) => {
      const id = input.sessionID ?? ""
      if (!notes.has(id)) {
        let text = ""
        try {
          const session = id ? await client.session.get({ path: { id } }) : undefined
          if (!session?.data?.parentID) {
            const raw = await $`sh ${directory}/.claude/hooks/handoff-start.sh`
              .env({ ...process.env, CLAUDE_PROJECT_DIR: directory })
              .quiet()
              .nothrow()
              .text()
            text = raw.trim() ? JSON.parse(raw).hookSpecificOutput?.additionalContext ?? "" : ""
          }
        } catch {
          text = ""
        }
        notes.set(id, text)
      }
      const text = notes.get(id)
      if (text) output.system.push(text)
    },
  }
}
