# Stato dell'affinamento

- Iterazioni eseguite: 0
- Iterazioni consecutive senza progressi: 0
- Ultimo prototipo: —
- Ultima revisione di coerenza: —
- Prossima revisione di coerenza: dopo l'iterazione 5 o, dopo LCA, alla
  quinta change archiviata dall'ultima, se arriva prima
- Change archiviate dall'ultima revisione di coerenza: 0 (l'evento di
  archiviazione lo aumenta di uno, la revisione di coerenza lo azzera; alla
  quinta la revisione è dovuta)
- Ultima revisione d'impegno confermata: —

## Traguardi

| Traguardo | Criterio | Stato |
|---|---|---|
| LCO | scopo, principi, fuori ambito e condizioni di successo confermati dall'utente | aperto |
| LCA 1 | nessuna voce aperta di priorità A (dopo LCA: nessuna tra le voci del perimetro del LCA; le voci A nate dopo hanno il loro cancello) | — |
| LCA 2 | nessun [da verificare] nelle sezioni di architettura senza voce o rischio accettato | — |
| LCA 3 | ogni decisione D coperta da prototipo, fonte o decisione dell'utente; una D nata in una change, dai test della change archiviata | — |
| LCA 4 | prova dall'inizio alla fine con il modello di produzione, sul banco dichiarato in `progetto.md` (casi, ripetizioni per modello, soglia di ammissione, dati o semi di taratura e di verifica; un banco più piccolo è un rischio accettato), `confermata` con la portata piena, o `parziale` con i punti falliti tra i rischi accettati; una verifica su dati non usati per tarare o una prova reale, oppure un rischio accettato | — |
| LCA 5 | ultima revisione d'impegno confermata | — |
| IOC | ogni change del piano archiviata o rinviata dall'utente; nessuna voce A aperta o rischio accettato; prova dall'inizio alla fine ripetuta sul prodotto con lo stesso banco e la stessa soglia; ogni condizione di successo (CS-n) misurata sul prodotto o rischio accettato; conferma dell'utente | — |

## Backlog

Stati: `aperta`, `in corso`, `chiusa`, `bloccata`, `non conclusa`, `rinviata`.
`RE = Prob. × Imp.` (`Prob.` probabilità che l'ipotesi sia falsa, `Imp.`
impatto sulla specifica, entrambi da 1 a 3). Priorità: A se blocca altre
voci o un criterio LCA, oppure `RE ≥ 6`, B se `RE` 3–4, C se `RE ≤ 2`.
Tipi: `inv`, `ric`, `pro`, `dif`, uniti da `+` (`SKILL.md`, Notazione).
Una riga dice la questione, che cosa tocca e il suo cancello; alla chiusura l'esito è una frase con il rimando a `ESITO.md`: la storia della voce sta nel diario.
A ogni revisione di coerenza, e dopo LCA a ogni archiviazione di una change,
le voci chiuse e le domande decise passano in `stato-archivio.md`, con le
stesse tabelle. La soglia dello script di controllo conta solo ciò che si
può accorciare: storia, voci chiuse, domande decise e testi di contorno,
non le righe delle voci aperte, delle domande aperte e delle change non
ancora archiviate. Oltre la soglia si accorcia ciò che è storia (la riga di
una change archiviata tiene nome, che cosa copre, dipendenze e stato; un
traguardo raggiunto tiene data e rimando; il testo completo va
nell'archivio), mai il testo di una voce aperta.

| # | Questione | Tipo | Prob. | Imp. | RE | Pri. | Dipende da | Stato | Esito |
|---|---|---|---|---|---|---|---|---|---|

## Implementazione

Dopo LCA: il piano delle change di OpenSpec (`openspec/changes/`), in ordine
di dipendenza. Ogni decisione D sta in almeno una change o è rinviata con il
motivo; ogni condizione di successo sta nella change che la misura sul
prodotto, o è un rischio accettato. La change che porta la prova di un
traguardo contiene solo la prova. Stati: `da fare`, `in corso`, `archiviata`, `rinviata`.

| # | Change | Copre (D, Q, CS) | Dipende da | Stato |
|---|---|---|---|---|

## Misure lunghe

Misure di un'ora o più, tenute fuori dalle change (`dopo-lca.md`, «Misure
lunghe»): si eseguono una alla volta quando la macchina è libera, prima del
traguardo che ne dipende. La riga si toglie quando la sua voce Q è chiusa.

| Misura | Comando | Durata | Chiude | Entro quando | Stato |
|---|---|---|---|---|---|

## Dopo LCA

Questioni emerse dopo il traguardo LCA: non bloccano l'implementazione.
Ogni voce dichiara quali P, D o prove tocca («Tocca: …»); quelle che ne
contraddicono una vanno in un incremento, con i suoi traguardi in testa.
Ogni voce di priorità A o B dice nel testo prima di quale change va chiusa
(«Prima della change N»).

| # | Questione | Tipo | Pri. | Stato |
|---|---|---|---|---|

## Rifiniture

Dopo LCA: difetti e residui che non toccano garanzie, numeri, dati o
sicurezza e non bloccano una change né la prova di un traguardo (testo e
forma delle uscite, residui di conteggio di un banco, pulizie; l'esperienza
d'uso va nell'elenco del modo leggero). Si fanno in un blocco unico alla
fine dell'incremento, prima della sua prova o revisione d'impegno
(`dopo-lca.md`, «Rifiniture alla fine»).

| # | Rifinitura | Trovata in | Stato |
|---|---|---|---|

## Incremento <nome>

Solo se serve: voci che toccano basi di LCA, con i traguardi «LCO <nome>»,
«LCA <nome>» e «IOC <nome>» aggiunti nella tabella dei traguardi. Ogni
criterio ha dall'inizio la sua voce o la sua domanda U, prova dall'inizio
alla fine compresa; fino al suo LCA le voci citano le condizioni di successo
che portano.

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
