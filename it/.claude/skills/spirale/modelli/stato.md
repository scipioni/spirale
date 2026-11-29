# Stato dell'affinamento

- Iterazioni eseguite: 0
- Iterazioni consecutive senza progressi: 0
- Ultimo prototipo: —
- Prossima revisione di coerenza: dopo l'iterazione 5 o, dopo LCA, alla
  terza change archiviata dall'ultima, se arriva prima
- Ultima revisione d'impegno confermata: —

## Traguardi

| Traguardo | Criterio | Stato |
|---|---|---|
| LCO | scopo, principi, fuori ambito e condizioni di successo confermati dall'utente | aperto |
| LCA 1 | nessuna voce aperta di priorità A | — |
| LCA 2 | nessun [da verificare] nelle sezioni di architettura senza voce o rischio accettato | — |
| LCA 3 | ogni decisione D coperta da prototipo, fonte o decisione dell'utente; una D nata in una change, dai test della change archiviata | — |
| LCA 4 | prova dall'inizio alla fine con il modello di produzione, `confermata` o `parziale` con i punti falliti tra i rischi accettati; una verifica su dati non usati per tarare o una prova reale, oppure un rischio accettato | — |
| LCA 5 | ultima revisione d'impegno confermata | — |
| IOC | ogni change del piano archiviata o rinviata dall'utente; prova dall'inizio alla fine ripetuta sul prodotto; conferma dell'utente | — |

## Backlog

Stati: `aperta`, `in corso`, `chiusa`, `bloccata`, `non conclusa`.
`RE = P × I` (P probabilità che l'ipotesi sia falsa, I impatto sulla specifica,
entrambi da 1 a 3). Priorità: A se blocca altre voci o un criterio LCA, oppure `RE ≥ 6`, B se `RE` 3–4, C se
`RE ≤ 2`. Una riga sta sotto i 200 caratteri: i dettagli stanno in `ESITO.md`.
A ogni revisione di coerenza le voci chiuse e le domande decise passano in
`stato-archivio.md`, con le stesse tabelle.

| # | Questione | Tipo | P | I | RE | Pri. | Dipende da | Stato | Esito |
|---|---|---|---|---|---|---|---|---|---|

## Implementazione

Dopo LCA: il piano delle change di OpenSpec (`openspec/changes/`), in ordine
di dipendenza. Ogni decisione D sta in almeno una change o è rinviata con il
motivo. Stati: `da fare`, `in corso`, `archiviata`, `rinviata`.

| # | Change | Copre (D, Q) | Dipende da | Stato |
|---|---|---|---|---|

## Dopo LCA

Questioni emerse dopo il traguardo LCA: non bloccano l'implementazione.
Ogni voce dichiara quali P, D o prove tocca («Tocca: …»); quelle che ne
contraddicono una vanno in un incremento, con i suoi traguardi in testa.

| # | Questione | Tipo | Pri. | Stato |
|---|---|---|---|---|

## Incremento <nome>

Solo se serve: voci che toccano basi di LCA, con i traguardi «LCO <nome>» e
«LCA <nome>» aggiunti nella tabella dei traguardi.

| # | Questione | Tipo | Pri. | Stato |
|---|---|---|---|---|

## Domande per l'utente

Decisioni di prodotto o requisiti che il ciclo non prende da solo. Ognuna con
raccomandazione e scelta provvisoria adottata nel frattempo.

| # | Domanda | Raccomandazione | Scelta provvisoria | Dal |
|---|---|---|---|---|

## Rischi accettati

Rischi che l'utente ha accettato al posto di una prova (criteri LCA 2 e 4).
La riga si scrive solo dopo la risposta dell'utente: citare il rischio in una
revisione non basta.

| Rischio | Tocca | Accettato dall'utente il |
|---|---|---|
