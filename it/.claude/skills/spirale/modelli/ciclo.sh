#!/bin/sh
# Il ciclo esterno della skill spirale: un'iterazione per sessione, finché non c'è un motivo per fermarsi. Ogni
# iterazione parte da un contesto vuoto e rilegge solo i file: una sessione lunga rilegge a ogni richiesta tutto
# ciò che ha già fatto. opencode non ha un ciclo suo; con Claude Code è il modo predefinito, /loop /spirale solo per poche iterazioni da guardare. Si lancia
# dalla radice del progetto:
#
#     sh .claude/skills/spirale/modelli/ciclo.sh [numero massimo di iterazioni, predefinito 20]
#
# Si ferma quando controlla.py --contesto esce con 3 (i file mostrano un motivo per fermarsi: la sua riga
# «STOP:») o fallisce, quando un'iterazione chiude la risposta con una riga «STOP: <motivo>» (un motivo che solo l'agente
# può giudicare), quando un'iterazione fallisce, o dopo il massimo. Ambiente: SPIRALE_AGENT, claude (predefinito,
# esegue claude -p) oppure opencode (esegue opencode run); CHECK_ARGS, le opzioni di controlla.py per questo
# progetto (progetto.md, «Script di controllo»); CLAUDE_ARGS oppure OPENCODE_ARGS, le opzioni dell'agente
# (modello, permessi: senza una persona davanti i permessi vanno dati qui o nelle impostazioni del progetto).
set -u
massimo=${1:-20}
skill=.claude/skills/spirale
registro=${TMPDIR:-/tmp}/spirale-ciclo.$$
case ${SPIRALE_AGENT:-claude} in
  claude|opencode) ;;
  *) echo "SPIRALE_AGENT deve essere claude oppure opencode"; exit 2 ;;
esac
n=0
while [ "$n" -lt "$massimo" ]; do
  # shellcheck disable=SC2086
  python3 "$skill/modelli/controlla.py" --contesto ${CHECK_ARGS:-} > "$registro" 2>&1
  codice=$?
  if [ "$codice" -eq 3 ]; then
    grep '^STOP:' "$registro"
    rm -f "$registro"
    exit 0
  fi
  if [ "$codice" -ne 0 ]; then
    cat "$registro"
    echo "lo script di controllo è fallito (uscita $codice): ciclo fermato, nessuna iterazione parte su file che non ha letto"
    rm -f "$registro"
    exit 1
  fi
  # shellcheck disable=SC2086
  {
    if [ "${SPIRALE_AGENT:-claude}" = opencode ]; then
      opencode run ${OPENCODE_ARGS:-} "Carica la skill spirale ed esegui un'iterazione."
    else
      claude -p ${CLAUDE_ARGS:-} "Carica la skill spirale ed esegui un'iterazione."
    fi
    echo $? > "$registro.uscita"
  } | tee "$registro"
  esito=$(cat "$registro.uscita")
  rm -f "$registro.uscita"
  if [ "$esito" -ne 0 ]; then
    echo "l'iterazione è fallita (uscita $esito): ciclo fermato"
    rm -f "$registro"
    exit 1
  fi
  if grep -q '^STOP:' "$registro"; then
    rm -f "$registro"
    exit 0
  fi
  n=$((n + 1))
done
rm -f "$registro"
echo "$massimo iterazioni eseguite: ciclo fermato"
