// Carica HANDOFF.md all'avvio di ogni sessione di opencode, come fa l'hook SessionStart in Claude Code: esegue
// lo stesso script (.claude/hooks/handoff-start.sh, che richiede jq) e ne aggiunge il testo al prompt di sistema. Le
// sessioni dei sottoagenti non lo ricevono. API dei plugin di opencode 1.x (hook restituiti dalla funzione; il motore V2 li ignora).
import type { Plugin } from "@opencode-ai/plugin"

export const HandoffStart: Plugin = async ({ $, client, directory }) => {
  const notes = new Map<string, string>() // una lettura per sessione: la nota e git come erano al suo avvio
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
