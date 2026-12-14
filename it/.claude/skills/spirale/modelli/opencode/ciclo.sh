#!/bin/sh
# Il ciclo della skill spirale per opencode, che non ne ha uno suo: un'iterazione per sessione (opencode run),
# finché non c'è un motivo per fermarsi. Si lancia dalla radice del progetto:
#
#     sh .claude/skills/spirale/modelli/opencode/ciclo.sh [numero massimo di iterazioni, predefinito 20]
#
# Si ferma quando controlla.py --contesto esce con 3 (i file mostrano un motivo per fermarsi: la sua riga
# «STOP:»), quando un'iterazione chiude la risposta con una riga «STOP: <motivo>» (un motivo che solo l'agente
# può giudicare), quando un'iterazione fallisce, o dopo il massimo. Ambiente: CHECK_ARGS, le opzioni di
# controlla.py per questo progetto (progetto.md, «Script di controllo»); OPENCODE_ARGS, le opzioni di opencode run
# (modello, agente, permessi).
set -u
massimo=${1:-20}
skill=.claude/skills/spirale
registro=${TMPDIR:-/tmp}/spirale-ciclo.$$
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
  # shellcheck disable=SC2086
  { opencode run ${OPENCODE_ARGS:-} "Carica la skill spirale ed esegui un'iterazione."; echo $? > "$registro.uscita"; } | tee "$registro"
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
