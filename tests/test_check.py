#!/usr/bin/env python3
"""Tests of the scripts of the method, in both languages: a minimal project on which it must pass, and broken variants
on which it must fail with the expected message. The rule "the criterion passes its own test", applied to the
script. Standard library only:

    python3 tests/test_check.py
"""
import json
import os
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
               project="project.md", seeds="docs/spirale/seeds.md", month="docs/spirale/journal/2026-12.md",
               note="docs/spirale/journal/README.md"),
    tool=(".claude/skills/spirale/templates/archive-journal.py", "--spirale", "docs/spirale", "--keep", "--dry-run", "--context"),
    words=dict(iteration="iteration", entries="open entries: 2", last="last journal entries"),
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
        ("journal split in month files", [("journal", "## 2026-12-01 · iteration 1 · initialization\n- Type / verdict: initialization / —\n\n", ""),
                                          ("month", "", "# Journal of the spiral: 2026-12\n\n## 2026-12-01 · iteration 1 · initialization\n- Type / verdict: initialization / —\n")], "OK", ""),
        ("archived change counted in a month file", [("journal", "\n## 2026-12-02 · event · change 1 `core` archived\n- Touches: D1\n", ""),
                                                     ("month", "", "# Journal of the spiral: 2026-12\n\n## 2026-12-02 · event · change 1 `core` archived\n- Touches: D1\n")], "OK", ""),
        ("journal over 30 KB", [("journal", "- Touches: D1\n", "- Touches: D1\n" + "x" * 31000)], "W", "move the older entries"),
        ("journal entry over the cap", [("journal", "- Touches: D1\n", "- Touches: D1\n- " + "x" * 1600 + "\n")], "W", "1 entries over 1500 characters"),
        ("journal-from is silent on long old entries", [("journal", "- Touches: D1\n", "- Touches: D1\n- " + "x" * 1600 + "\n")], "OK", "", ["--journal-from", "2026-12-03"]),
        ("cap-from is silent on long old entries", [("journal", "- Touches: D1\n", "- Touches: D1\n- " + "x" * 1600 + "\n")], "OK", "", ["--cap-from", "2026-12-03"]),
        ("cap-from leaves the check of the format", [("journal", "## 2026-12-01 · iteration 2", "## 2026-11-20 · a note\n- " + "x" * 1600 + "\n\n## 2026-12-01 · iteration 2")], "W", 'neither "iteration N" nor "event"', ["--cap-from", "2026-12-03"]),
        ("a long entry in a month file is not reported", [("journal", "\n## 2026-12-02 · event · change 1 `core` archived\n- Touches: D1\n", ""),
                                                          ("month", "", "## 2026-12-02 · event · change 1 `core` archived\n- Touches: D1\n- " + "x" * 1600 + "\n")], "OK", ""),
        ("gate of an increment's entry archived", [("state", "## Accepted risks", "## Increment phase 2\n\n| # | Question | Type | Pri. | Status |\n|---|---|---|---|---|\n| Q4 | Morning summary. Before change 1 | prototype | B | open |\n\n## Accepted risks")], "E", "Q4 is open but its gate"),
        ("gate of a backlog entry on an unknown change", [("state", "| Q2 | Is one SQLite file enough?", "| Q2 | Is one SQLite file enough? Before change 7")], "E", 'Q2: the gate names change "7"'),
        ("validation seed reused by another run", [("project", "| 2 | validation | P-001 |", "| 2 | validation | P-001 |\n| 2 | validation | change 2 `export` (generator `gen.py`) |")], "E", "seed register: seed 2 is validation"),
        ("calibration seed reused as validation with another generator", [("project", "| 2 | validation | P-001 |", "| 2 | validation | P-001 |\n| 1 | validation | change 2 `export` (generator `gen.py`) |")], "E", "seed register: seed 1 is validation"),
        ("reuse of a seed declared", [("project", "| 2 | validation | P-001 |", "| 2 | validation | P-001 |\n| 2 | validation (reused) | change 2 `export` (generator `gen.py`) |")], "OK", ""),
        ("spent validation seed used to calibrate", [("project", "| 2 | validation | P-001 |", "| 2 | validation | P-001 |\n| 2 | calibration | P-002 (spent as validation by P-001) |")], "OK", ""),
        ("seed that calibrates and validates the same run", [("project", "| 2 | validation | P-001 |", "| 2 | validation | P-001 |\n| 1 | validation | P-001 |")], "E", "seed register: seed 1 is validation"),
        ("seed register in its file and still in project.md", [("seeds", "", "# Seed register\n\n| Seed | Use | Run |\n|---|---|---|\n| 1 | calibration | P-001 |\n| 2 | validation | P-001 |\n")], "W", "seeds.md is read and the"),
        ("the same run lists its validation seed twice", [("project", "| 2 | validation | P-001 |", "| 2 | validation | P-001 |\n| 2 | validation | P-001 (rerun after a fix) |")], "OK", ""),
        ("a date after the gate is not a change", [("state", "Before change 2", "Before change 2 and 2026-12-20")], "OK", ""),
        ("event without touches behind an entry with the same heading", [("journal", "- Touches: D1\n", "- Touches: D1\n\n## 2026-12-03 · event · U1 decided\n- Touches: D2\n"),
                                                                         ("month", "", "## 2026-12-03 · event · U1 decided\n- Updated: D2\n")], "E", 'event without "Touches'),
        ("a file in the journal folder that is not a month is not journal", [("note", "", "## 2026-12-01 · iteration 9 · a note\n")], "OK", ""),
        ("backlog with the columns Prob. and Imp. and three-letter types", [("state", "| Type | P | I | RE |", "| Type | Prob. | Imp. | RE |"), ("state", "| prototype | 2 |", "| pro | 2 |"),
                                                                            ("state", "| research | 1 |", "| res+pro | 1 |")], "OK", ""),
        ("backlog with the earlier columns P and I and one-letter types", [("state", "| prototype | 2 |", "| P | 2 |"), ("state", "| research | 1 |", "| R+P | 1 |")], "OK", ""),
    ])

IT = dict(
    script="it/.claude/skills/spirale/modelli/controlla.py", root="--radice", project="--progetto",
    labels=("ERRORE", "AVVISO"), clean="0 errori, 0 avvisi",
    paths=dict(spec="docs/architettura.md", state="docs/affinamento/stato.md", journal="docs/affinamento/diario.md",
               review="docs/affinamento/revisioni/R01.md", outcome="prototipi/001-un-processo/ESITO.md",
               project="progetto.md", seeds="docs/affinamento/semi.md", month="docs/affinamento/diario/2026-12.md",
               note="docs/affinamento/diario/README.md"),
    tool=("it/.claude/skills/spirale/modelli/archivia-diario.py", "--affinamento", "docs/affinamento", "--tieni", "--prova", "--contesto"),
    words=dict(iteration="iterazione", entries="voci aperte: 2", last="ultime voci del diario"),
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
        ("diario diviso in file per mese", [("journal", "## 2026-12-01 · iterazione 1 · inizializzazione\n- Tipo / verdetto: inizializzazione / —\n\n", ""),
                                            ("month", "", "# Diario della spirale: 2026-12\n\n## 2026-12-01 · iterazione 1 · inizializzazione\n- Tipo / verdetto: inizializzazione / —\n")], "OK", ""),
        ("change archiviata contata in un file del mese", [("journal", "\n## 2026-12-02 · evento · change 1 `nucleo` archiviata\n- Tocca: D1\n", ""),
                                                           ("month", "", "# Diario della spirale: 2026-12\n\n## 2026-12-02 · evento · change 1 `nucleo` archiviata\n- Tocca: D1\n")], "OK", ""),
        ("diario oltre 30 KB", [("journal", "- Tocca: D1\n", "- Tocca: D1\n" + "x" * 31000)], "W", "sposta le voci più vecchie"),
        ("voce del diario oltre il tetto", [("journal", "- Tocca: D1\n", "- Tocca: D1\n- " + "x" * 1600 + "\n")], "W", "1 voci oltre 1500 caratteri"),
        ("diario-da tace sulle voci lunghe vecchie", [("journal", "- Tocca: D1\n", "- Tocca: D1\n- " + "x" * 1600 + "\n")], "OK", "", ["--diario-da", "2026-12-03"]),
        ("tetto-da tace sulle voci lunghe vecchie", [("journal", "- Tocca: D1\n", "- Tocca: D1\n- " + "x" * 1600 + "\n")], "OK", "", ["--tetto-da", "2026-12-03"]),
        ("tetto-da lascia il controllo del formato", [("journal", "## 2026-12-01 · iterazione 2", "## 2026-11-20 · una nota\n- " + "x" * 1600 + "\n\n## 2026-12-01 · iterazione 2")], "W", "né «iterazione N» né «evento»", ["--tetto-da", "2026-12-03"]),
        ("una voce lunga in un file del mese non è segnalata", [("journal", "\n## 2026-12-02 · evento · change 1 `nucleo` archiviata\n- Tocca: D1\n", ""),
                                                                ("month", "", "## 2026-12-02 · evento · change 1 `nucleo` archiviata\n- Tocca: D1\n- " + "x" * 1600 + "\n")], "OK", ""),
        ("cancello archiviato di una voce di un incremento", [("state", "## Rischi accettati", "## Incremento fase 2\n\n| # | Questione | Tipo | Pri. | Stato |\n|---|---|---|---|---|\n| Q4 | Riepilogo del mattino. Prima della change 1 | prototipo | B | aperta |\n\n## Rischi accettati")], "E", "Q4 è aperta ma il suo cancello"),
        ("cancello di una voce del backlog su una change inesistente", [("state", "| Q2 | Basta un file SQLite?", "| Q2 | Basta un file SQLite? Prima della change 7")], "E", "Q2: il cancello nomina la change «7»"),
        ("seme di verifica riusato da un'altra prova", [("project", "| 2 | verifica | P-001 |", "| 2 | verifica | P-001 |\n| 2 | verifica | change 2 `esporta` (generatore `genera.py`) |")], "E", "registro dei semi: il seme 2 è di verifica"),
        ("seme di taratura riusato come verifica con un altro generatore", [("project", "| 2 | verifica | P-001 |", "| 2 | verifica | P-001 |\n| 1 | verifica | change 2 `esporta` (generatore `genera.py`) |")], "E", "registro dei semi: il seme 1 è di verifica"),
        ("riuso di un seme dichiarato", [("project", "| 2 | verifica | P-001 |", "| 2 | verifica | P-001 |\n| 2 | verifica (riusato) | change 2 `esporta` (generatore `genera.py`) |")], "OK", ""),
        ("seme di verifica consumato usato per tarare", [("project", "| 2 | verifica | P-001 |", "| 2 | verifica | P-001 |\n| 2 | taratura | P-002 (consumato come verifica da P-001) |")], "OK", ""),
        ("seme che tara e verifica la stessa prova", [("project", "| 2 | verifica | P-001 |", "| 2 | verifica | P-001 |\n| 1 | verifica | P-001 |")], "E", "registro dei semi: il seme 1 è di verifica"),
        ("registro dei semi nel suo file e ancora in progetto.md", [("seeds", "", "# Registro dei semi\n\n| Seme | Uso | Prova |\n|---|---|---|\n| 1 | taratura | P-001 |\n| 2 | verifica | P-001 |\n")], "W", "si legge semi.md e non la"),
        ("la stessa prova elenca due volte il suo seme di verifica", [("project", "| 2 | verifica | P-001 |", "| 2 | verifica | P-001 |\n| 2 | verifica | P-001 (ripetizione dopo una correzione) |")], "OK", ""),
        ("una data dopo il cancello non è una change", [("state", "Prima della change 2", "Prima della change 2 e 2026-12-20")], "OK", ""),
        ("evento senza tocca dietro una voce con lo stesso titolo", [("journal", "- Tocca: D1\n", "- Tocca: D1\n\n## 2026-12-03 · evento · U1 deciso\n- Tocca: D2\n"),
                                                                     ("month", "", "## 2026-12-03 · evento · U1 deciso\n- Aggiornati: D2\n")], "E", "evento senza «Tocca"),
        ("un file nella cartella del diario che non è un mese non è diario", [("note", "", "## 2026-12-01 · iterazione 9 · una nota\n")], "OK", ""),
        ("backlog con le colonne Prob. e Imp. e i tipi di tre lettere", [("state", "| Tipo | P | I | RE |", "| Tipo | Prob. | Imp. | RE |"), ("state", "| prototipo | 2 |", "| pro | 2 |"),
                                                                         ("state", "| ricerca | 1 |", "| ric+pro | 1 |")], "OK", ""),
        ("backlog con le colonne precedenti P e I e i tipi di una lettera", [("state", "| prototipo | 2 |", "| P | 2 |"), ("state", "| ricerca | 1 |", "| R+P | 1 |")], "OK", ""),
    ])


def build(lang: dict, tmp: str, edits=()) -> None:
    files = dict(lang["files"])
    for key, old, new in edits:
        if key not in files and old == "":  # a file the minimal project does not have (a month file of the journal)
            files[key] = new
            continue
        assert old in files[key], f"the fixture has no {old!r} in {key}"
        files[key] = files[key].replace(old, new)
    for key, text in files.items():
        path = Path(tmp) / lang["paths"][key]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")


def run(lang: dict, edits=(), extra=()) -> tuple[int, str]:
    with tempfile.TemporaryDirectory() as tmp:
        build(lang, tmp, edits)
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

    def expect(self, lang: dict, kind: str, fragment: str, code: int, out: str) -> None:
        if kind == "OK":
            self.assertEqual(code, 0, out)
            self.assertIn(lang["clean"], out)
            return
        label = lang["labels"][0 if kind == "E" else 1]
        hits = [l for l in out.splitlines() if l.startswith(label + ":") and fragment in l]
        self.assertTrue(hits, f"no {label} with {fragment!r} in:\n{out}")
        self.assertEqual(code, 1 if kind == "E" else 0, out)

    def test_broken_variants(self):
        for lang in (EN, IT):
            for name, edits, kind, fragment, *extra in lang["cases"]:
                with self.subTest(script=lang["script"], case=name):
                    self.expect(lang, kind, fragment, *run(lang, edits, *extra))

    def test_the_seed_register_in_its_own_file(self):
        """The register next to state.md gives what the section of project.md gave, and the messages name that file."""
        for lang in (EN, IT):
            register = lang["files"]["project"].partition("## ")[2]
            move = [("project", "## " + register, ""), ("seeds", "", "# " + register)]
            old, new = (Path(lang["paths"][k]).name for k in ("project", "seeds"))
            with self.subTest(script=lang["script"], case="minimal"):
                self.expect(lang, "OK", "", *run(lang, move))
            cases = [c for c in lang["cases"] if any(key == "project" for key, _, _ in c[1])]
            self.assertGreater(len(cases), 5)
            for name, edits, kind, fragment, *extra in cases:
                with self.subTest(script=lang["script"], case=name):
                    code, out = run(lang, move + [("seeds" if key == "project" else key, a, b) for key, a, b in edits], *extra)
                    self.expect(lang, kind, fragment, code, out)
                    self.assertNotIn(old, out)
            code, out = run(lang, move + [("seeds", "| 2 |", "| 9 |")])  # the validation seed of the run is not there
            self.assertEqual(code, 1, out)
            self.assertIn(new, out)

    def test_the_two_languages_have_the_same_cases(self):
        self.assertEqual(len(EN["cases"]), len(IT["cases"]))
        self.assertEqual([(len(e), k) for _, e, k, *_ in EN["cases"]], [(len(e), k) for _, e, k, *_ in IT["cases"]])


class Journal(unittest.TestCase):
    """The tool that moves the older entries to the month files, and the check script on what it leaves."""

    def call(self, lang: dict, tmp: str, *args: str) -> tuple[int, str]:
        tool, folder_arg, folder, *_ = lang["tool"]
        r = subprocess.run([sys.executable, str(ROOT / tool), lang["root"], tmp, folder_arg, folder, *args],
                           capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr

    def check(self, lang: dict, tmp: str, *args: str) -> tuple[int, str]:
        r = subprocess.run([sys.executable, str(ROOT / lang["script"]), lang["root"], tmp,
                            lang["project"], str(Path(tmp) / lang["paths"]["project"]), *args], capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr

    def test_entries_move_unchanged_and_are_still_counted(self):
        for lang in (EN, IT):
            keep, dry = lang["tool"][3], lang["tool"][4]
            with self.subTest(script=lang["tool"][0]), tempfile.TemporaryDirectory() as tmp:
                build(lang, tmp)
                journal, month = Path(tmp) / lang["paths"]["journal"], Path(tmp) / lang["paths"]["month"]
                before = journal.read_text(encoding="utf-8")
                code, out = self.call(lang, tmp, keep, "1", dry)
                self.assertEqual(code, 0, out)
                self.assertEqual(journal.read_text(encoding="utf-8"), before, "the dry run wrote")
                self.assertFalse(month.exists())
                code, out = self.call(lang, tmp, keep, "1")
                self.assertEqual(code, 0, out)
                after, moved = journal.read_text(encoding="utf-8"), month.read_text(encoding="utf-8")
                self.assertEqual(after.count("\n## "), 1)
                self.assertEqual(moved.count("\n## "), 2)
                first = before.index("## ")
                self.assertEqual(moved[moved.index("## "):] + after[after.index("## "):], before[first:])  # byte for byte
                self.assertEqual(after[:after.index("## ")], before[:first])
                code, out = self.check(lang, tmp)
                self.assertEqual(code, 0, out)
                self.assertIn(lang["clean"], out)
                code, out = self.call(lang, tmp, keep, "1")  # nothing left to move: the files stay as they are
                self.assertEqual(code, 0, out)
                self.assertEqual(journal.read_text(encoding="utf-8"), after)
                self.assertEqual(month.read_text(encoding="utf-8"), moved)

    def test_the_format_in_a_comment_is_not_an_entry(self):
        for lang in (EN, IT):
            with self.subTest(script=lang["tool"][0]), tempfile.TemporaryDirectory() as tmp:
                word = lang["words"]["iteration"]
                build(lang, tmp, [("journal", f"\n## 2026-12-01 · {word} 1", f"\n<!-- Format:\n## YYYY-MM-DD · {word} N\n-->\n\n## 2026-12-01 · {word} 1")])
                code, out = self.call(lang, tmp, lang["tool"][3], "1")
                self.assertEqual(code, 0, out)
                journal = (Path(tmp) / lang["paths"]["journal"]).read_text(encoding="utf-8")
                self.assertIn("<!-- Format:", journal)
                self.assertNotIn("YYYY", (Path(tmp) / lang["paths"]["month"]).read_text(encoding="utf-8"))
                code, out = self.check(lang, tmp)
                self.assertEqual(code, 0, out)

    def test_a_month_file_that_ends_later_stops_the_move(self):
        for lang in (EN, IT):
            with self.subTest(script=lang["tool"][0]), tempfile.TemporaryDirectory() as tmp:
                word = lang["words"]["iteration"]
                build(lang, tmp, [("month", "", f"## 2026-12-09 · {word} 9 · later\n")])
                before = (Path(tmp) / lang["paths"]["journal"]).read_text(encoding="utf-8")
                code, out = self.call(lang, tmp, lang["tool"][3], "1")
                self.assertEqual(code, 1, out)
                self.assertEqual((Path(tmp) / lang["paths"]["journal"]).read_text(encoding="utf-8"), before)

    def test_line_endings_stay_and_an_interrupted_move_is_not_repeated(self):
        for lang in (EN, IT):
            keep = lang["tool"][3]
            with self.subTest(script=lang["tool"][0]), tempfile.TemporaryDirectory() as tmp:
                build(lang, tmp)
                journal, month = Path(tmp) / lang["paths"]["journal"], Path(tmp) / lang["paths"]["month"]
                journal.write_bytes(journal.read_bytes().replace(b"\n", b"\r\n"))
                before = journal.read_bytes()
                first = before.index(b"## ")
                second = before.index(b"## ", first + 1)
                month.parent.mkdir()
                month.write_bytes(before[first:second])  # as a move interrupted after the month file was written
                code, out = self.call(lang, tmp, keep, "1")
                self.assertEqual(code, 0, out)
                after, moved = journal.read_bytes(), month.read_bytes()
                self.assertEqual(moved + after[after.index(b"## "):], before[first:])  # no entry twice, every \r\n in place
                self.assertFalse(list(month.parent.glob("*.tmp")))
                code, out = self.call(lang, tmp, keep, "0")
                self.assertEqual(code, 2, out)

    def test_context_reads_ranges_and_odd_rows(self):
        for lang in (EN, IT):
            flag = lang["tool"][5]
            with self.subTest(script=lang["script"]), tempfile.TemporaryDirectory() as tmp:
                build(lang, tmp, [("state", "| U1 |", "| U7 |\n| U1 |"), ("state", "| 1 | `", "| 13 |\n| 1 | `"),
                                  ("spec", "## 10.", "- See Q1-Q3 and D1–D2.\n\n## 10.")])
                code, out = self.check(lang, tmp, flag)
                self.assertEqual(code, 0, out)
                code, out = self.check(lang, tmp, flag, "Q2", "", "D2")
                self.assertEqual(code, 0, out)
                spec = lang["paths"]["spec"]
                self.assertRegex(out.split("== D2")[0], rf"{spec}:\d+: - .*Q1-Q3")
                self.assertRegex(out.split("== D2")[1], rf"{spec}:\d+: - .*D1–D2")

    def test_context_prints_the_start_and_the_citations(self):
        for lang in (EN, IT):
            flag = lang["tool"][5]
            with self.subTest(script=lang["script"]), tempfile.TemporaryDirectory() as tmp:
                build(lang, tmp)
                self.call(lang, tmp, lang["tool"][3], "1")
                code, out = self.check(lang, tmp, flag)
                self.assertEqual(code, 0, out)
                for fragment in (lang["words"]["entries"], lang["words"]["last"], "C: Q2", "Q3 B"):
                    self.assertIn(fragment, out)
                self.assertRegex(out, r":\d+: 2 \w+ · ")  # the change not archived
                self.assertNotIn("Q1 ", out.split(lang["words"]["entries"])[1])  # closed: not listed
                code, out = self.check(lang, tmp, flag, "Q2", "D1")
                self.assertEqual(code, 0, out)
                state, spec, journal = (lang["paths"][k] for k in ("state", "spec", "journal"))
                self.assertRegex(out, rf"{state}:\d+: \| Q2 \|")
                self.assertRegex(out, rf"{spec}:\d+: .*\(Q2\)")
                self.assertRegex(out, rf"{spec}:\d+: \| D1 \|")
                self.assertRegex(out, rf"{journal}:\d+: ## .*1")  # the journal entry that cites D1, by its heading
                self.assertNotIn("Q3", out.split("== D1")[0].replace("Q2, Q3", ""))

    def test_context_says_when_the_loop_stops(self):
        cases = {
            "EN": [
                ("milestones", [("state", "| LCA 4 | end-to-end run |", "| LCA 1 | no A | yes |\n| LCA 2 | markers | yes |\n| LCA 3 | D backed | yes |\n| LCA 4 | end-to-end run |")], "LCA criteria 1-4 met"),
                ("nothing open", [("state", "| C | — | open |", "| C | — | closed |"), ("state", "| B | — | open |", "| B | — | closed |"), ("state", "| 1 | to do |", "| 1 | archived |")], "no backlog entry open"),
                ("no progress", [("state", "without progress: 0", "without progress: 3")], "3 iterations in a row without progress"),
                ("review waiting", [("state", "after iteration 5", "after iteration 2")], "R02 waits for the user's confirmation"),
            ],
            "IT": [
                ("traguardi", [("state", "| LCA 4 | prova dall'inizio alla fine |", "| LCA 1 | nessuna A | sì |\n| LCA 2 | marcatori | sì |\n| LCA 3 | D coperte | sì |\n| LCA 4 | prova dall'inizio alla fine |")], "criteri LCA 1-4 soddisfatti"),
                ("niente di aperto", [("state", "| C | — | aperta |", "| C | — | chiusa |"), ("state", "| B | — | aperta |", "| B | — | chiusa |"), ("state", "| 1 | da fare |", "| 1 | archiviata |")], "nessuna voce aperta"),
                ("senza progressi", [("state", "senza progressi: 0", "senza progressi: 3")], "3 iterazioni di fila senza progressi"),
                ("revisione in attesa", [("state", "dopo l'iterazione 5", "dopo l'iterazione 2")], "R02 aspetta la conferma dell'utente"),
            ],
        }
        for lang, key, proposal in ((EN, "EN", "# R02 — Commitment review: LCA proposal\n"),
                                    (IT, "IT", "# R02 — Revisione d'impegno: proposta LCA\n")):
            flag = lang["tool"][5]
            with self.subTest(script=lang["script"], case="none"), tempfile.TemporaryDirectory() as tmp:
                build(lang, tmp)
                code, out = self.check(lang, tmp, flag)
                self.assertEqual(code, 0, out)
                self.assertNotIn("STOP", out)
            for name, edits, fragment in cases[key]:
                with self.subTest(script=lang["script"], case=name), tempfile.TemporaryDirectory() as tmp:
                    build(lang, tmp, edits)
                    review = Path(tmp) / lang["paths"]["review"]
                    second = review.with_name("R02.md")
                    if name in ("review waiting", "revisione in attesa"):
                        second.write_text(proposal.replace("LCA proposal", "a plain review").replace("proposta LCA", "una revisione qualsiasi"), encoding="utf-8")
                        code, out = self.check(lang, tmp, flag)  # one ordinary review pending: it is replaced, no stop
                        self.assertEqual(code, 0, out)
                        second.write_text(proposal, encoding="utf-8")
                    code, out = self.check(lang, tmp, flag)
                    self.assertEqual(code, 3, out)
                    self.assertEqual(out.strip().splitlines()[-1].split(":")[0], "STOP", out)
                    self.assertIn(fragment, out)
                    code, out = self.check(lang, tmp, flag, "Q2")  # with IDs: no stop line
                    self.assertEqual(code, 0, out)

    def test_context_names_the_parts_to_read(self):
        table = {"EN": "## Profile\n\n| Feature | yes/no |\n|---|---|\n| Reference to replicate | no |\n| Multiple sessions on the same repository | %s |\n| Two ways of working | %s |\n\n",
                 "IT": "## Profilo\n\n| Caratteristica | sì/no |\n|---|---|\n| Riferimento da replicare | no |\n| Più sessioni sullo stesso repository | %s |\n| Due modi di lavoro | %s |\n\n"}
        for lang, key, head, word, parts, section, due, lca in (
                (EN, "EN", "read: ", "no", ("after-lca.md", "reviews.md", "two-modes.md", "sessions.md"), "## Seed register",
                 ("after iteration 5", "after iteration 2"), "| LCA 5 | review confirmed | yes |\n"),
                (IT, "IT", "da leggere: ", "no", ("dopo-lca.md", "revisioni.md", "due-modi.md", "sessioni.md"), "## Registro dei semi",
                 ("dopo l'iterazione 5", "dopo l'iterazione 2"), "| LCA 5 | revisione confermata | sì |\n")):
            flag = lang["tool"][5]
            after, reviews, modes, sessions = parts
            milestone = "| LCA 4 |"
            cases = [
                ("no profile", [], [modes, sessions]),  # an existing project: every feature counts as yes
                ("two modes and sessions off", [("project", section, table[key] % (word, word) + section)], []),
                ("a placeholder counts as yes", [("project", section, table[key] % (word, "<…>") + section)], [modes]),
                ("LCA confirmed", [("state", milestone, lca + milestone)], [after, modes, sessions]),
                ("LCA confirmed, features off", [("state", milestone, lca + milestone),
                                                 ("project", section, table[key] % (word, word) + section)], [after]),
                ("coherence review due", [("state", *due)], [reviews, modes, sessions]),
            ]
            for name, edits, expected in cases:
                with self.subTest(script=lang["script"], case=name), tempfile.TemporaryDirectory() as tmp:
                    build(lang, tmp, edits)
                    code, out = self.check(lang, tmp, flag)
                    self.assertIn(code, (0, 3), out)
                    first = out.splitlines()[0]
                    if expected:
                        self.assertEqual(first, head + ", ".join(expected), out)
                    else:
                        self.assertNotIn(head, out)
                    for part in expected:  # a part the script names is a file of the skill
                        self.assertTrue((ROOT / lang["script"]).parent.parent.joinpath(part).is_file(), part)
                    code, out = self.check(lang, tmp, flag, "Q2")  # with IDs: no line
                    self.assertNotIn(head, out)
            with self.subTest(script=lang["script"], case="a commitment review waits"), tempfile.TemporaryDirectory() as tmp:
                build(lang, tmp)
                (Path(tmp) / lang["paths"]["review"]).with_name("R02.md").write_text("# R02\n", encoding="utf-8")
                code, out = self.check(lang, tmp, flag)
                self.assertEqual(out.splitlines()[0], head + ", ".join([reviews, modes, sessions]), out)

    def test_a_versioned_raw_output_is_reported(self):
        for lang, folder in ((EN, "prototypes/001-one-process"), (IT, "prototipi/001-un-processo")):
            with self.subTest(script=lang["script"]), tempfile.TemporaryDirectory() as tmp:
                build(lang, tmp)
                heavy, ignored = Path(tmp) / folder / "raw.json", Path(tmp) / folder / "ignored.json"
                heavy.parent.mkdir(parents=True, exist_ok=True)
                heavy.write_bytes(b"0" * 600_000)
                ignored.write_bytes(b"0" * 600_000)
                code, out = self.check(lang, tmp)  # not a repository yet: nothing is versioned
                self.assertIn(lang["clean"], out)
                git = ["git", "-C", tmp, "-c", "init.defaultBranch=main"]
                subprocess.run([*git, "init", "-q"], check=True, capture_output=True)
                subprocess.run([*git, "add", str(heavy)], check=True, capture_output=True)
                code, out = self.check(lang, tmp)
                self.assertEqual(code, 0, out)
                self.assertIn(f"{lang['labels'][1]}: 1 ", out)
                self.assertIn("raw.json", out)
                self.assertNotIn("ignored.json", out)

    def test_the_session_cost_counts_each_answer_once(self):
        def row(ident: str, day: str, read: int, side: bool = False, brief: str | None = None) -> str:
            content = [dict(type="tool_use", name="Agent", input=dict(prompt=brief))] if brief is not None else []
            return json.dumps(dict(timestamp=f"{day}T10:00:00.000Z", requestId="r" + ident, isSidechain=side,
                                   message=dict(id=ident, content=content,
                                                usage=dict(input_tokens=1, cache_creation_input_tokens=999,
                                                           cache_read_input_tokens=read, output_tokens=500_000)))) + "\n"

        for script, flags, words in (
                (".claude/skills/spirale/templates/session-cost.py", ("--transcripts", "--from"),
                 ("total", "75% of the tokens read", "delegations: 1, brief of 40 characters", "ERROR",
                  "subagent steps: 2 at the median, one in ten over 2, the longest 2; 0 over 200 steps")),
                ("it/.claude/skills/spirale/modelli/costo-sessioni.py", ("--trascrizioni", "--dal"),
                 ("totale", "75% dei token letti", "deleghe: 1, consegna di 40 caratteri", "ERRORE",
                  "passi dei sottoagenti: 2 alla mediana, uno su dieci oltre 2, il più lungo 2; 0 oltre 200 passi"))):
            with self.subTest(script=script), tempfile.TemporaryDirectory() as tmp:
                main, sub = Path(tmp) / "s1.jsonl", Path(tmp) / "s1" / "subagents" / "agent-a.jsonl"
                sub.parent.mkdir(parents=True)
                first = row("m1", "2026-12-01", 1_000_000, brief="x" * 40)
                main.write_text(first + first + "not json\n" + row("m0", "2026-11-30", 9_000_000), encoding="utf-8")
                sub.write_text(row("m2", "2026-12-01", 2_000_000, True) + row("m3", "2026-12-02", 1_000_000, True), encoding="utf-8")
                r = subprocess.run([sys.executable, str(ROOT / script), flags[0], tmp, flags[1], "2026-12-01"],
                                   capture_output=True, text=True)
                out = r.stdout + r.stderr
                self.assertEqual(r.returncode, 0, out)
                self.assertNotIn("2026-11-30", out)  # before the first day asked for
                self.assertRegex(out, r"2026-12-01\s+2\s+0[.,]0M\s+3[.,]0M\s+1[.,]0M")  # the repeated answer once
                self.assertRegex(out, rf"{words[0]}\s+3\s+0[.,]0M\s+4[.,]0M\s+1[.,]5M")
                for fragment in (*words[1:3], words[4]):
                    self.assertIn(fragment, out)
                self.assertNotIn("xxxx", out)  # no text of the sessions
                r = subprocess.run([sys.executable, str(ROOT / script), flags[0], str(Path(tmp) / "none")],
                                   capture_output=True, text=True)
                self.assertEqual(r.returncode, 1, r.stdout)
                self.assertIn(words[3], r.stdout)

    def test_the_session_cost_reads_the_opencode_database(self):
        import sqlite3
        for script, flags, words in (
                (".claude/skills/spirale/templates/session-cost.py", ("--root", "--from"),
                 ("total", "75% of the tokens read", "delegations: 2, brief of 40 characters", "ERROR",
                  "subagent steps: 2 at the median, one in ten over 2, the longest 2; 0 over 200 steps")),
                ("it/.claude/skills/spirale/modelli/costo-sessioni.py", ("--radice", "--dal"),
                 ("totale", "75% dei token letti", "deleghe: 2, consegna di 40 caratteri", "ERRORE",
                  "passi dei sottoagenti: 2 alla mediana, uno su dieci oltre 2, il più lungo 2; 0 oltre 200 passi"))):
            with self.subTest(script=script), tempfile.TemporaryDirectory() as tmp:
                db, project = Path(tmp) / "opencode.db", Path(tmp) / "project"
                con = sqlite3.connect(db)
                con.execute("CREATE TABLE session (id TEXT, parent_id TEXT, directory TEXT)")
                con.execute("CREATE TABLE message (id TEXT, session_id TEXT, time_created INTEGER, data TEXT)")
                con.execute("CREATE TABLE part (id TEXT, session_id TEXT, time_created INTEGER, data TEXT)")
                con.executemany("INSERT INTO session VALUES (?, ?, ?)", [("s1", None, str(project)), ("s2", "s1", str(project / "sub")),
                                                                         ("s9", None, str(Path(tmp) / "other"))])
                day = lambda d: int(__import__("datetime").datetime.fromisoformat(d + "T10:00:00+00:00").timestamp() * 1000)

                def answer(ident, sid, d, read, role="assistant"):
                    data = dict(role=role, time=dict(created=day(d)),
                                tokens=dict(input=1, output=400_000, reasoning=100_000, cache=dict(read=read, write=999)))
                    return (ident, sid, day(d), json.dumps(data))

                con.executemany("INSERT INTO message VALUES (?, ?, ?, ?)", [
                    answer("m0", "s1", "2026-11-30", 9_000_000), answer("m1", "s1", "2026-12-01", 1_000_000),
                    answer("m2", "s2", "2026-12-01", 2_000_000), answer("m3", "s2", "2026-12-02", 1_000_000),
                    answer("m4", "s1", "2026-12-01", 5_000_000, role="user"), answer("m9", "s9", "2026-12-01", 7_000_000)])
                tool = lambda name: json.dumps(dict(type="tool", tool=name, state=dict(input=dict(prompt="x" * 40))))
                con.executemany("INSERT INTO part VALUES (?, ?, ?, ?)", [("p1", "s1", day("2026-12-01"), tool("task")),
                                                                        ("p2", "s1", day("2026-12-01"), tool("subagent")),
                                                                        ("p3", "s1", day("2026-12-01"), tool("bash"))])
                con.commit()
                con.close()
                r = subprocess.run([sys.executable, str(ROOT / script), flags[0], str(project), "--opencode", str(db), flags[1], "2026-12-01"],
                                   capture_output=True, text=True)
                out = r.stdout + r.stderr
                self.assertEqual(r.returncode, 0, out)
                self.assertNotIn("2026-11-30", out)
                self.assertRegex(out, rf"{words[0]}\s+3\s+0[.,]0M\s+4[.,]0M\s+1[.,]5M")  # the other folder and the user message do not count
                for fragment in (*words[1:3], words[4]):
                    self.assertIn(fragment, out)
                self.assertNotIn("xxxx", out)
                r = subprocess.run([sys.executable, str(ROOT / script), "--opencode", str(Path(tmp) / "none.db")], capture_output=True, text=True)
                self.assertEqual(r.returncode, 1, r.stdout)
                self.assertIn(words[3], r.stdout)


class Loop(unittest.TestCase):
    """The outer loop, with a fake check script and a fake agent on the PATH: no model is called."""

    SCRIPTS = ((".claude/skills/spirale/templates/loop.sh", "templates/check.py"),
               ("it/.claude/skills/spirale/modelli/ciclo.sh", "modelli/controlla.py"))

    def loop(self, script: str, check: str, agent: str, check_code: int, agent_body: str, maximum: str = "2"):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fake = root / ".claude/skills/spirale" / check
            fake.parent.mkdir(parents=True)
            fake.write_text(f"import sys\nprint('STOP: files say so')\nsys.exit({check_code})\n", encoding="utf-8")
            bin_dir = root / "bin"
            bin_dir.mkdir()
            exe = bin_dir / agent
            exe.write_text(f"#!/bin/sh\necho call >> {root}/calls\n{agent_body}\n", encoding="utf-8")
            exe.chmod(0o755)
            env = dict(os.environ, PATH=f"{bin_dir}:{os.environ['PATH']}", SPIRALE_AGENT=agent, TMPDIR=tmp)
            done = subprocess.run(["sh", str(ROOT / script), maximum], cwd=tmp, env=env, capture_output=True, text=True)
            calls = (root / "calls").read_text().count("call") if (root / "calls").exists() else 0
            return done.returncode, done.stdout + done.stderr, calls

    def test_the_loop_stops_for_the_files_the_agent_a_failure_or_the_maximum(self):
        for script, check in self.SCRIPTS:
            for agent in ("claude", "opencode"):
                with self.subTest(script=script, agent=agent):
                    self.assertEqual(self.loop(script, check, agent, 3, "exit 0")[::2], (0, 0))  # the files stop it: no session
                    code, out, calls = self.loop(script, check, agent, 0, "echo 'STOP: a question for the user'")
                    self.assertEqual((code, calls), (0, 1), out)
                    code, out, calls = self.loop(script, check, agent, 0, "exit 7")
                    self.assertEqual((code, calls), (1, 1), out)
                    code, out, calls = self.loop(script, check, agent, 0, "echo done")
                    self.assertEqual((code, calls), (0, 2), out)  # the maximum

    def test_an_unknown_agent_is_refused(self):
        for script, check in self.SCRIPTS:
            self.assertEqual(self.loop(script, check, "other", 0, "exit 0")[::2], (2, 0))


class Skill(unittest.TestCase):
    """What is read at every start has a cap: a file that only grows is paid at every iteration."""

    CAP = 25_000  # bytes of SKILL.md; 1.11 was 26.2 KB in English

    def test_the_core_of_the_skill_stays_under_its_cap(self):
        for skill in (".claude/skills/spirale", "it/.claude/skills/spirale"):
            with self.subTest(skill=skill):
                size = len((ROOT / skill / "SKILL.md").read_bytes())
                self.assertLessEqual(size, self.CAP, (
                    f"{skill}/SKILL.md is {size} bytes, over the cap of {self.CAP}: for every rule added, merge or "
                    "remove one, or turn it into a check of the script. Move a section to a part read on request only "
                    "if most iterations do not need it: a file opened on request costs a request."))

    def test_every_part_named_by_the_skill_exists(self):
        import re
        for skill in (".claude/skills/spirale", "it/.claude/skills/spirale"):
            folder = ROOT / skill
            for part in folder.glob("*.md"):
                for name in set(re.findall(r"`((?:templates/|modelli/)?[a-z-]+\.(?:md|py|yaml))`", part.read_text(encoding="utf-8"))):
                    with self.subTest(part=str(part.relative_to(ROOT)), name=name):
                        project = name in ("state.md", "state-archive.md", "journal.md", "parity.md", "reference.md",
                                           "stato.md", "stato-archivio.md", "diario.md", "parita.md", "riferimento.md")
                        self.assertTrue(project or (folder / name).is_file() or (folder / "templates" / name).is_file()
                                        or (folder / "modelli" / name).is_file(), f"{name} is named but is not in {skill}")


if __name__ == "__main__":
    unittest.main()
