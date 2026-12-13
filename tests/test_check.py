#!/usr/bin/env python3
"""Tests of the check script, in both languages: a minimal project on which it must pass, and broken variants
on which it must fail with the expected message. The rule "the criterion passes its own test", applied to the
script. Standard library only:

    python3 tests/test_check.py
"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

EN = dict(
    script=".claude/skills/spirale/templates/check.py", root="--root", project="--project",
    labels=("ERROR", "WARNING"), clean="0 errors, 0 warnings",
    paths=dict(spec="docs/architecture.md", state="docs/spirale/state.md", journal="docs/spirale/journal.md",
               review="docs/spirale/reviews/R01.md", outcome="prototypes/001-one-process/OUTCOME.md",
               project="project.md"),
    files=dict(
        spec="""# Specification (draft 3)

## 0. Scope

| # | Stakeholder | Condition | Measure |
|---|---|---|---|
| CS1 | user | the answer arrives within 1 s | run P-001, point 1; on the product in change 2 |

## 3. Architecture

- Storage is a single SQLite file [to verify] (Q2).

## 10. Decision log

| # | Decision | Why |
|---|---|---|
| D1 | Single process | prototype P-001 |
| D2 | JSON export | user decision U1 |
""",
        state="""# State of the spiral

- Iterations run: 2
- Iterations in a row without progress: 0
- Next coherence review: after iteration 5
- Changes archived since the last coherence review: 1
- Last confirmed commitment review: R01

## Milestones

| Milestone | Criterion | Status |
|---|---|---|
| LCO | scope and principles confirmed | yes |
| LCA 4 | end-to-end run | yes, with an accepted risk (U2) |

## Backlog

| # | Question | Type | P | I | RE | Pri. | Depends on | Status | Outcome |
|---|---|---|---|---|---|---|---|---|---|
| Q1 | Does one process hold the load? | prototype | 2 | 3 | 6 | A | — | closed | confirmed, P-001 |
| Q2 | Is one SQLite file enough? | research | 1 | 2 | 2 | C | — | open | |

## After LCA

| # | Question | Type | P | I | RE | Pri. | Depends on | Status | Outcome |
|---|---|---|---|---|---|---|---|---|---|
| Q3 | Export of large files. Before change 2 | prototype | 2 | 2 | 4 | B | — | open | |

## Accepted risks

| Risk | Touches | Accepted |
|---|---|---|
| Bench smaller than the one of the success condition (U2) | LCA 4 | 2026-12-01 |

## Questions for the user

| # | Question | Recommendation | Status |
|---|---|---|---|
| U1 | Which export format? | JSON | decided 2026-12-01 |
| U2 | Accept the smaller bench? | yes | decided 2026-12-01 |

## Implementation

| # | Change | Covers (D, Q, CS) | Depends on | Status |
|---|---|---|---|---|
| 1 | `core` | D1 | — | archived |
| 2 | `export` | D2, Q2, Q3, CS1 | 1 | to do |
""",
        journal="""# Journal of the spiral

## 2026-12-01 · iteration 1 · initialization
- Type / verdict: initialization / —

## 2026-12-01 · iteration 2 · P-001 one process
- Type / verdict: prototype / confirmed

## 2026-12-02 · event · change 1 `core` archived
- Touches: D1
""",
        review="# R01 — Commitment review\n",
        outcome="""# P-001 — one process

## Question

Does one process hold the load?

## Hypothesis and success criterion

- Hypothesis: yes
- Calibration data: seed 1
- Validation data: seed 2

| Point | Threshold | Result |
|---|---|---|
| 1 | p95 under 1 s | yes |

## Results

p95 0.4 s

## Verdict

- Verdict before the check: confirmed
- Criterion reinterpreted: no
- Failed points: none
- Scope: full
- Verdict: `confirmed` — the point is yes

## Independent check

- Reviewer: fresh subagent
- Reviewer's verdict: confirmed — in agreement
""",
        project="""# Project

## Seed register

| Seed | Use | Run |
|---|---|---|
| 1 | calibration | P-001 |
| 2 | validation | P-001 |
"""),
    cases=[
        ("iteration counter", [("state", "Iterations run: 2", "Iterations run: 3")], "E", "state.md counts 3 iterations"),
        ("event without touches", [("journal", "- Touches: D1\n", "")], "E", 'event without "Touches'),
        ("to verify without entry", [("spec", " (Q2).", ".")], "E", "[to verify] without a Q entry"),
        ("to verify with closed entry", [("spec", " (Q2).", " (Q1).")], "E", "entries that are not open"),
        ("decision without backing", [("spec", "prototype P-001 |", "it seemed right |")], "E", "D1: no recognizable backing"),
        ("unknown decision cited", [("spec", "SQLite file", "SQLite file (D9)")], "E", "cites D9"),
        ("unknown entry cited", [("state", "Export of large files", "Export of large files (Q9)")], "E", "cites Q9"),
        ("archived counter", [("state", "coherence review: 1", "coherence review: 2")], "E", "counts 2 changes archived"),
        ("review due at the third change", [("state", "coherence review: 1", "coherence review: 3"),
                                            ("journal", "- Touches: D1\n", "- Touches: D1\n\n## 2026-12-02 · event · change 3 `a` archived\n- Touches: D1\n\n## 2026-12-02 · event · change 4 `b` archived\n- Touches: D1\n")],
         "W", "coherence review overdue: 3"),
        ("review overdue at the fourth", [("state", "coherence review: 1", "coherence review: 4"),
                                          ("journal", "- Touches: D1\n", "- Touches: D1\n\n## 2026-12-02 · event · change 3 `a` archived\n- Touches: D1\n\n## 2026-12-02 · event · change 4 `b` archived\n- Touches: D1\n\n## 2026-12-02 · event · change 5 `c` archived\n- Touches: D1\n")],
         "E", "coherence review overdue: 4"),
        ("not archived does not count", [("journal", "- Touches: D1\n", "- Touches: D1\n\n## 2026-12-02 · event · change 2 `export` implemented (not archived)\n- Touches: D2\n")], "OK", ""),
        ("decision not covered", [("state", "D2, Q2, Q3, CS1", "Q2, Q3, CS1")], "E", "plan: D2 is neither covered"),
        ("dependency on a later change", [("state", "| D1 | — | archived", "| D1 | 2 | archived")], "E", "does not come earlier"),
        ("dependency on a missing change", [("state", "CS1 | 1 | to do", "CS1 | 7 | to do")], "E", "depends on change 7"),
        ("unknown change status", [("state", "CS1 | 1 | to do", "CS1 | 1 | someday")], "E", "unknown status"),
        ("open entry only in archived changes", [("state", "| D1 | — | archived", "| D1, Q2 | — | archived"), ("state", "D2, Q2, Q3, CS1", "D2, Q3, CS1")],
         "E", "Q2 is open but assigned only to archived"),
        ("success condition without a change", [("state", "D2, Q2, Q3, CS1", "D2, Q2, Q3"), ("spec", "; on the product in change 2", "")],
         "E", "CS1: no change in the plan measures it"),
        ("success condition without a measure", [("spec", "run P-001, point 1; on the product in change 2 |", "|")], "E", "CS1: success condition without a measure"),
        ("gate on an archived change", [("state", "Before change 2", "Before change 1")], "E", "Q3 is open but its gate"),
        ("gate on a missing change", [("state", "Before change 2", "Before change 7")], "E", "which is not in the plan"),
        ("priority A without a gate", [("state", "Export of large files. Before change 2 | prototype | 2 | 2 | 4 | B", "Export of large files | prototype | 2 | 3 | 6 | A")], "W", "Q3: open priority A entry without a gate"),
        ("point without result", [("outcome", "under 1 s | yes |", "under 1 s | |")], "E", "point 1 without a yes or no"),
        ("no criterion table", [("outcome", "| Point | Threshold | Result |\n|---|---|---|\n| 1 | p95 under 1 s | yes |\n", "")], "E", "criterion table"),
        ("no verdict", [("outcome", "- Verdict: `confirmed` — the point is yes\n", "")], "E", "verdict missing"),
        ("check without scope", [("outcome", "- Scope: full\n", "")], "E", 'without the "Scope" line'),
        ("check without first verdict", [("outcome", "- Verdict before the check: confirmed\n", "")], "E", 'without "Verdict before the check"'),
        ("seed both calibration and validation", [("outcome", "Validation data: seed 2", "Validation data: seed 1")], "E", "seed 1 is both"),
        ("validation seed not in the register", [("project", "| 2 | validation | P-001 |\n", "")], "E", "is not in the seed register"),
        ("risk without date", [("state", "| LCA 4 | 2026-12-01 |", "| LCA 4 | yes |")], "E", "accepted risk without the date"),
        ("risk cited without section", [("state", "## Accepted risks\n\n| Risk | Touches | Accepted |\n|---|---|---|\n| Bench smaller than the one of the success condition (U2) | LCA 4 | 2026-12-01 |\n", "")],
         "E", '"Accepted risks" section is missing'),
        ("entry closed as a risk not listed", [("state", "closed | confirmed, P-001 |", "closed | accepted risk |")], "E", "Q1: closed as an accepted risk"),
        ("journal entry in neither format", [("journal", "## 2026-12-01 · iteration 2", "## 2026-11-20 · a note\n\n## 2026-12-01 · iteration 2")], "W", "neither"),
        ("journal-from silences old entries", [("journal", "## 2026-12-01 · iteration 2", "## 2026-11-20 · a note\n\n## 2026-12-01 · iteration 2")], "OK", "", ["--journal-from", "2026-12-01"]),
        ("prototypes-from skips old outcomes", [("outcome", "- Scope: full\n", "")], "OK", "", ["--prototypes-from", "2"]),
        ("outcome in progress", [("outcome", "# P-001 — one process\n", "# P-001 — one process\n\n- **Status**: in progress\n"), ("outcome", "under 1 s | yes |", "under 1 s | |"),
                                 ("outcome", "- Verdict: `confirmed` — the point is yes\n", ""), ("project", "| 2 | validation |", "| 2 | validation (in progress) |")], "W", "in progress, checks on results"),
        ("outcome in progress with a result", [("outcome", "# P-001 — one process\n", "# P-001 — one process\n\n- **Status**: in progress\n")], "E", "already has a result"),
        ("finished run, seed still in progress", [("project", "| 2 | validation |", "| 2 | validation (in progress) |")], "E", "is still \"validation (in progress)\""),
        ("lettered change ids", [("state", "| 1 | `core`", "| C1 | `core`"), ("state", "| 2 | `export`", "| C2 | `export`"), ("state", "CS1 | 1 | to do", "CS1 | C1 | to do"),
                                 ("state", "Before change 2", "Before change C2"), ("journal", "change 1 `core` archived", "change C1 `core` archived")], "OK", ""),
        ("lettered change ids, gate archived", [("state", "| 1 | `core`", "| C1 | `core`"), ("state", "| 2 | `export`", "| C2 | `export`"), ("state", "CS1 | 1 | to do", "CS1 | C1 | to do"),
                                                ("state", "Before change 2", "Before change C1"), ("journal", "change 1 `core` archived", "change C1 `core` archived")], "E", "Q3 is open but its gate"),
        ("open entries, open questions and changes to do are not counted in the size of the state",
         [("state", "| Q2 | Is one SQLite file enough?", "| Q2 | Is one SQLite file enough? " + "x" * 41000),
          ("state", "| U2 | Accept", "| U3 | Which color? " + "x" * 30000 + " | blue | open |\n| U2 | Accept"),
          ("state", "| 2 | `export`", "| 2 | `export`: " + "x" * 30000)], "OK", ""),
        ("shortenable state over 25 KB names its largest sections", [("state", "| Q1 | Does one process hold the load?", "| Q1 | Does one process hold the load? " + "x" * 26000)], "W", 'largest sections: "Backlog" 26 KB'),
        ("condition of an increment carried by its entry", [("spec", "| D2 | JSON export", "| CS2 | user | the summary arrives every morning | run P-001, point 1 |\n| D2 | JSON export"),
                                                            ("state", "## Accepted risks", "## Increment phase 2\n\n| # | Question | Type | Pri. | Status |\n|---|---|---|---|---|\n| Q4 | Morning summary (CS2) | prototype | B | open |\n\n## Accepted risks")], "OK", ""),
        ("condition of an increment with its entry closed", [("spec", "| D2 | JSON export", "| CS2 | user | the summary arrives every morning | run P-001, point 1 |\n| D2 | JSON export"),
                                                             ("state", "## Accepted risks", "## Increment phase 2\n\n| # | Question | Type | Pri. | Status |\n|---|---|---|---|---|\n| Q4 | Morning summary (CS2) | prototype | B | closed |\n\n## Accepted risks")], "E", "CS2: no change in the plan measures it"),
    ])

IT = dict(
    script="it/.claude/skills/spirale/modelli/controlla.py", root="--radice", project="--progetto",
    labels=("ERRORE", "AVVISO"), clean="0 errori, 0 avvisi",
    paths=dict(spec="docs/architettura.md", state="docs/affinamento/stato.md", journal="docs/affinamento/diario.md",
               review="docs/affinamento/revisioni/R01.md", outcome="prototipi/001-un-processo/ESITO.md",
               project="progetto.md"),
    files=dict(
        spec="""# Specifica (bozza 3)

## 0. Scopo

| # | Stakeholder | Condizione | Misura |
|---|---|---|---|
| CS1 | utente | la risposta arriva entro 1 s | prova P-001, punto 1; sul prodotto nella change 2 |

## 3. Architettura

- L'archivio è un solo file SQLite [da verificare] (Q2).

## 10. Registro delle decisioni

| # | Decisione | Perché |
|---|---|---|
| D1 | Un solo processo | prototipo P-001 |
| D2 | Esportazione in JSON | decisione dell'utente U1 |
""",
        state="""# Stato dell'affinamento

- Iterazioni eseguite: 2
- Iterazioni consecutive senza progressi: 0
- Prossima revisione di coerenza: dopo l'iterazione 5
- Change archiviate dall'ultima revisione di coerenza: 1
- Ultima revisione d'impegno confermata: R01

## Traguardi

| Traguardo | Criterio | Stato |
|---|---|---|
| LCO | scopo e principi confermati | sì |
| LCA 4 | prova dall'inizio alla fine | sì, con un rischio accettato (U2) |

## Backlog

| # | Questione | Tipo | P | I | RE | Pri. | Dipende da | Stato | Esito |
|---|---|---|---|---|---|---|---|---|---|
| Q1 | Un processo regge il carico? | prototipo | 2 | 3 | 6 | A | — | chiusa | confermata, P-001 |
| Q2 | Basta un file SQLite? | ricerca | 1 | 2 | 2 | C | — | aperta | |

## Dopo LCA

| # | Questione | Tipo | P | I | RE | Pri. | Dipende da | Stato | Esito |
|---|---|---|---|---|---|---|---|---|---|
| Q3 | Esportazione di file grandi. Prima della change 2 | prototipo | 2 | 2 | 4 | B | — | aperta | |

## Rischi accettati

| Rischio | Tocca | Accettato |
|---|---|---|
| Banco più piccolo di quello della condizione di successo (U2) | LCA 4 | 2026-12-01 |

## Domande per l'utente

| # | Domanda | Raccomandazione | Stato |
|---|---|---|---|
| U1 | Quale formato di esportazione? | JSON | decisa 2026-12-01 |
| U2 | Accettare il banco più piccolo? | sì | decisa 2026-12-01 |

## Implementazione

| # | Change | Copre (D, Q, CS) | Dipende da | Stato |
|---|---|---|---|---|
| 1 | `nucleo` | D1 | — | archiviata |
| 2 | `esporta` | D2, Q2, Q3, CS1 | 1 | da fare |
""",
        journal="""# Diario dell'affinamento

## 2026-12-01 · iterazione 1 · inizializzazione
- Tipo / verdetto: inizializzazione / —

## 2026-12-01 · iterazione 2 · P-001 un processo
- Tipo / verdetto: prototipo / confermata

## 2026-12-02 · evento · change 1 `nucleo` archiviata
- Tocca: D1
""",
        review="# R01 — Revisione d'impegno\n",
        outcome="""# P-001 — un processo

## Domanda

Un processo regge il carico?

## Ipotesi e criterio di successo

- Ipotesi: sì
- Dati di taratura: seme 1
- Dati di verifica: seme 2

| Punto | Soglia | Esito |
|---|---|---|
| 1 | p95 sotto 1 s | sì |

## Risultati

p95 0,4 s

## Verdetto

- Verdetto prima della verifica: confermata
- Criterio reinterpretato: no
- Punti falliti: nessuno
- Portata: piena
- Verdetto: `confermata` — il punto è sì

## Verifica indipendente

- Revisore: sottoagente nuovo
- Verdetto del revisore: confermata — concorde
""",
        project="""# Progetto

## Registro dei semi

| Seme | Uso | Prova |
|---|---|---|
| 1 | taratura | P-001 |
| 2 | verifica | P-001 |
"""),
    cases=[
        ("contatore delle iterazioni", [("state", "Iterazioni eseguite: 2", "Iterazioni eseguite: 3")], "E", "stato.md conta 3 iterazioni"),
        ("evento senza tocca", [("journal", "- Tocca: D1\n", "")], "E", "evento senza «Tocca"),
        ("da verificare senza voce", [("spec", " (Q2).", ".")], "E", "[da verificare] senza voce Q"),
        ("da verificare con voce chiusa", [("spec", " (Q2).", " (Q1).")], "E", "con voci non aperte"),
        ("decisione senza copertura", [("spec", "prototipo P-001 |", "sembrava giusto |")], "E", "D1: nessuna copertura riconoscibile"),
        ("decisione citata inesistente", [("spec", "file SQLite", "file SQLite (D9)")], "E", "cita D9"),
        ("voce citata inesistente", [("state", "Esportazione di file grandi", "Esportazione di file grandi (Q9)")], "E", "cita Q9"),
        ("contatore delle archiviate", [("state", "revisione di coerenza: 1", "revisione di coerenza: 2")], "E", "conta 2 change archiviate"),
        ("revisione dovuta alla terza change", [("state", "revisione di coerenza: 1", "revisione di coerenza: 3"),
                                                ("journal", "- Tocca: D1\n", "- Tocca: D1\n\n## 2026-12-02 · evento · change 3 `a` archiviata\n- Tocca: D1\n\n## 2026-12-02 · evento · change 4 `b` archiviata\n- Tocca: D1\n")],
         "W", "revisione di coerenza scaduta: 3"),
        ("revisione scaduta alla quarta", [("state", "revisione di coerenza: 1", "revisione di coerenza: 4"),
                                           ("journal", "- Tocca: D1\n", "- Tocca: D1\n\n## 2026-12-02 · evento · change 3 `a` archiviata\n- Tocca: D1\n\n## 2026-12-02 · evento · change 4 `b` archiviata\n- Tocca: D1\n\n## 2026-12-02 · evento · change 5 `c` archiviata\n- Tocca: D1\n")],
         "E", "revisione di coerenza scaduta: 4"),
        ("non archiviata non conta", [("journal", "- Tocca: D1\n", "- Tocca: D1\n\n## 2026-12-02 · evento · change 2 `esporta` implementata (non archiviata)\n- Tocca: D2\n")], "OK", ""),
        ("decisione non coperta", [("state", "D2, Q2, Q3, CS1", "Q2, Q3, CS1")], "E", "piano: D2 non è coperta"),
        ("dipendenza da una change successiva", [("state", "| D1 | — | archiviata", "| D1 | 2 | archiviata")], "E", "che non viene prima"),
        ("dipendenza da una change inesistente", [("state", "CS1 | 1 | da fare", "CS1 | 7 | da fare")], "E", "dipende dalla change 7"),
        ("stato della change sconosciuto", [("state", "CS1 | 1 | da fare", "CS1 | 1 | un giorno")], "E", "stato sconosciuto"),
        ("voce aperta solo in change archiviate", [("state", "| D1 | — | archiviata", "| D1, Q2 | — | archiviata"), ("state", "D2, Q2, Q3, CS1", "D2, Q3, CS1")],
         "E", "Q2 è aperta ma assegnata solo a change archiviate"),
        ("condizione di successo senza change", [("state", "D2, Q2, Q3, CS1", "D2, Q2, Q3"), ("spec", "; sul prodotto nella change 2", "")],
         "E", "CS1: nessuna change del piano la misura"),
        ("condizione di successo senza misura", [("spec", "prova P-001, punto 1; sul prodotto nella change 2 |", "|")], "E", "CS1: condizione di successo senza misura"),
        ("cancello su una change archiviata", [("state", "Prima della change 2", "Prima della change 1")], "E", "Q3 è aperta ma il suo cancello"),
        ("cancello su una change inesistente", [("state", "Prima della change 2", "Prima della change 7")], "E", "che non è nel piano"),
        ("priorità A senza cancello", [("state", "Esportazione di file grandi. Prima della change 2 | prototipo | 2 | 2 | 4 | B", "Esportazione di file grandi | prototipo | 2 | 3 | 6 | A")], "W", "Q3: priorità A aperta senza cancello"),
        ("punto senza esito", [("outcome", "sotto 1 s | sì |", "sotto 1 s | |")], "E", "punto 1 senza esito"),
        ("manca la tabella del criterio", [("outcome", "| Punto | Soglia | Esito |\n|---|---|---|\n| 1 | p95 sotto 1 s | sì |\n", "")], "E", "manca la tabella"),
        ("manca il verdetto", [("outcome", "- Verdetto: `confermata` — il punto è sì\n", "")], "E", "verdetto mancante"),
        ("verifica senza portata", [("outcome", "- Portata: piena\n", "")], "E", "senza la riga «Portata»"),
        ("verifica senza primo verdetto", [("outcome", "- Verdetto prima della verifica: confermata\n", "")], "E", "senza «Verdetto prima della verifica»"),
        ("seme di taratura e di verifica", [("outcome", "Dati di verifica: seme 2", "Dati di verifica: seme 1")], "E", "il seme 1 è sia"),
        ("seme di verifica fuori dal registro", [("project", "| 2 | verifica | P-001 |\n", "")], "E", "non è nel registro dei semi"),
        ("rischio senza data", [("state", "| LCA 4 | 2026-12-01 |", "| LCA 4 | sì |")], "E", "rischio accettato senza data"),
        ("rischio citato senza sezione", [("state", "## Rischi accettati\n\n| Rischio | Tocca | Accettato |\n|---|---|---|\n| Banco più piccolo di quello della condizione di successo (U2) | LCA 4 | 2026-12-01 |\n", "")],
         "E", "manca la sezione «Rischi accettati»"),
        ("voce chiusa come rischio non elencata", [("state", "chiusa | confermata, P-001 |", "chiusa | rischio accettato |")], "E", "Q1: chiusa come rischio accettato"),
        ("voce del diario in nessun formato", [("journal", "## 2026-12-01 · iterazione 2", "## 2026-11-20 · una nota\n\n## 2026-12-01 · iterazione 2")], "W", "né «iterazione N» né «evento»"),
        ("diario-da tace sulle voci vecchie", [("journal", "## 2026-12-01 · iterazione 2", "## 2026-11-20 · una nota\n\n## 2026-12-01 · iterazione 2")], "OK", "", ["--diario-da", "2026-12-01"]),
        ("prototipi-da salta gli esiti vecchi", [("outcome", "- Portata: piena\n", "")], "OK", "", ["--prototipi-da", "2"]),
        ("esito in corso", [("outcome", "# P-001 — un processo\n", "# P-001 — un processo\n\n- **Stato**: in corso\n"), ("outcome", "sotto 1 s | sì |", "sotto 1 s | |"),
                            ("outcome", "- Verdetto: `confermata` — il punto è sì\n", ""), ("project", "| 2 | verifica |", "| 2 | verifica (in corso) |")], "W", "in corso, controlli su esiti"),
        ("esito in corso con un esito", [("outcome", "# P-001 — un processo\n", "# P-001 — un processo\n\n- **Stato**: in corso\n")], "E", "ha già un esito"),
        ("prova conclusa, seme ancora in corso", [("project", "| 2 | verifica |", "| 2 | verifica (in corso) |")], "E", "è ancora «verifica (in corso)»"),
        ("change con la sigla", [("state", "| 1 | `nucleo`", "| C1 | `nucleo`"), ("state", "| 2 | `esporta`", "| C2 | `esporta`"), ("state", "CS1 | 1 | da fare", "CS1 | C1 | da fare"),
                                 ("state", "Prima della change 2", "Prima della change C2"), ("journal", "change 1 `nucleo` archiviata", "change C1 `nucleo` archiviata")], "OK", ""),
        ("change con la sigla, cancello archiviato", [("state", "| 1 | `nucleo`", "| C1 | `nucleo`"), ("state", "| 2 | `esporta`", "| C2 | `esporta`"), ("state", "CS1 | 1 | da fare", "CS1 | C1 | da fare"),
                                                      ("state", "Prima della change 2", "Prima della change C1"), ("journal", "change 1 `nucleo` archiviata", "change C1 `nucleo` archiviata")], "E", "Q3 è aperta ma il suo cancello"),
        ("voci aperte, domande aperte e change da fare non contano nella dimensione dello stato",
         [("state", "| Q2 | Basta un file SQLite?", "| Q2 | Basta un file SQLite? " + "x" * 41000),
          ("state", "| U2 | Accettare", "| U3 | Quale colore? " + "x" * 30000 + " | blu | aperta |\n| U2 | Accettare"),
          ("state", "| 2 | `esporta`", "| 2 | `esporta`: " + "x" * 30000)], "OK", ""),
        ("stato accorciabile oltre 25 KB con le sezioni più grandi", [("state", "| Q1 | Un processo regge il carico?", "| Q1 | Un processo regge il carico? " + "x" * 26000)], "W", "sezioni più grandi: «Backlog» 26 KB"),
        ("condizione di un incremento portata dalla sua voce", [("spec", "| D2 | Esportazione in JSON", "| CS2 | utente | il riepilogo arriva ogni mattina | prova P-001, punto 1 |\n| D2 | Esportazione in JSON"),
                                                                ("state", "## Rischi accettati", "## Incremento fase 2\n\n| # | Questione | Tipo | Pri. | Stato |\n|---|---|---|---|---|\n| Q4 | Riepilogo del mattino (CS2) | prototipo | B | aperta |\n\n## Rischi accettati")], "OK", ""),
        ("condizione di un incremento con la voce chiusa", [("spec", "| D2 | Esportazione in JSON", "| CS2 | utente | il riepilogo arriva ogni mattina | prova P-001, punto 1 |\n| D2 | Esportazione in JSON"),
                                                            ("state", "## Rischi accettati", "## Incremento fase 2\n\n| # | Questione | Tipo | Pri. | Stato |\n|---|---|---|---|---|\n| Q4 | Riepilogo del mattino (CS2) | prototipo | B | chiusa |\n\n## Rischi accettati")], "E", "CS2: nessuna change del piano la misura"),
    ])


def run(lang: dict, edits=(), extra=()) -> tuple[int, str]:
    files = dict(lang["files"])
    for key, old, new in edits:
        assert old in files[key], f"the fixture has no {old!r} in {key}"
        files[key] = files[key].replace(old, new)
    with tempfile.TemporaryDirectory() as tmp:
        for key, text in files.items():
            path = Path(tmp) / lang["paths"][key]
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        r = subprocess.run([sys.executable, str(ROOT / lang["script"]), lang["root"], tmp,
                            lang["project"], str(Path(tmp) / lang["paths"]["project"]), *extra],
                           capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


class Check(unittest.TestCase):
    def test_the_minimal_project_passes(self):
        for lang in (EN, IT):
            with self.subTest(script=lang["script"]):
                code, out = run(lang)
                self.assertEqual(code, 0, out)
                self.assertIn(lang["clean"], out)

    def test_broken_variants(self):
        for lang in (EN, IT):
            error, warning = lang["labels"]
            for name, edits, kind, fragment, *extra in lang["cases"]:
                with self.subTest(script=lang["script"], case=name):
                    code, out = run(lang, edits, *extra)
                    if kind == "OK":
                        self.assertEqual(code, 0, out)
                        self.assertIn(lang["clean"], out)
                        continue
                    label = error if kind == "E" else warning
                    hits = [l for l in out.splitlines() if l.startswith(label + ":") and fragment in l]
                    self.assertTrue(hits, f"no {label} with {fragment!r} in:\n{out}")
                    self.assertEqual(code, 1 if kind == "E" else 0, out)

    def test_the_two_languages_have_the_same_cases(self):
        self.assertEqual(len(EN["cases"]), len(IT["cases"]))
        self.assertEqual([(len(e), k) for _, e, k, *_ in EN["cases"]], [(len(e), k) for _, e, k, *_ in IT["cases"]])


if __name__ == "__main__":
    unittest.main()
