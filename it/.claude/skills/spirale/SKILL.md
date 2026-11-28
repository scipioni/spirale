---
name: spirale
description: Esegue UNA iterazione autonoma di affinamento della specifica del progetto - sceglie la questione aperta a rischio più alto, studia il software di riferimento, cerca su internet le tecnologie attuali, costruisce un piccolo prototipo mirato, misura e aggiorna la specifica con le evidenze, fino al traguardo che la rende pronta per l'implementazione. Pensata per girare in ciclo senza intervento umano (/loop /spirale). Usare quando l'utente chiede di affinare, verificare o far evolvere la specifica tramite prototipi o ricerca.
argument-hint: "[questione o tema su cui concentrarsi, facoltativo]"
---

# Spirale: progettare per evidenze

Ogni invocazione esegue **una sola iterazione** completa e lascia il repository
coerente, così il ciclo si può interrompere e riprendere in qualunque momento.
Non fare domande all'utente durante l'iterazione: le scelte tecniche le prendi
tu; quelle di prodotto le registri come domande e prosegui con una scelta
provvisoria.

Il ciclo è una spirale guidata dal rischio: a ogni giro si affronta la
questione più rischiosa, la si risolve con un'evidenza e si aggiorna la
specifica. Non affina all'infinito: finisce al traguardo LCA.

Argomento facoltativo: `$ARGUMENTS`. Se presente, lavora sulla questione del
backlog che gli corrisponde (o aggiungila) invece di quella a priorità massima.

## File

Questa skill è la procedura generale. **Tutto ciò che è specifico del progetto
sta in `progetto.md`** accanto a questa skill: percorsi, sezioni della
specifica, ramo, regole di riservatezza, ambiente, autorizzazioni di spesa,
passi aggiuntivi di chiusura. Leggilo all'avvio di ogni iterazione; dove dice
qualcosa di diverso da qui, vale `progetto.md`.

| File | Ruolo |
|---|---|
| la specifica | **il prodotto del ciclo**: scopo, principi, architettura, decisioni `D<n>`, questioni aperte, fuori ambito |
| `riferimento.md` | dove sono sorgenti e istanze del software di riferimento e cosa è permesso fare (lo compila l'utente) |
| `stato.md` | traguardi, backlog con il rischio, domande per l'utente, contatori |
| `diario.md` | una voce per iterazione, solo in coda, mai riscritta |
| `parita.md` | inventario funzionale del riferimento e copertura nella specifica |
| `revisioni/R<NN>.md` | revisioni d'impegno per l'utente |
| `prototipi/NNN-slug/` | codice del prototipo ed `ESITO.md` |
| `openspec/` | dopo LCA: change e specifiche di comportamento del prodotto; la skill le legge, non le scrive |

I modelli dei file sono in `modelli/` (anche per `riferimento.md` e per una
specifica iniziale); i criteri per le scelte tecnologiche in
`criteri.md`, da leggere a ogni iterazione che comporta una scelta.

## Traguardi

Registrati in testa a `stato.md` e rivalutati a ogni revisione di coerenza.

- **LCO, obiettivi**: scopo, principi, fuori ambito e **condizioni di
  successo** confermati dall'utente. Le condizioni di successo dicono cosa
  deve essere vero perché il progetto riesca per ciascuno stakeholder; se la
  specifica non le ha, proponile come domanda U con una bozza provvisoria.
- **LCA, architettura**: la specifica è pronta per l'implementazione quando
  valgono tutte:
  1. nessuna voce aperta di priorità A;
  2. nessun **[da verificare]** nelle sezioni di architettura senza una voce
     di backlog o un rischio accettato esplicitamente dall'utente;
  3. ogni decisione D è coperta da un prototipo, da una fonte o da una
     decisione dell'utente;
  4. almeno una prova dall'inizio alla fine con il modello di produzione
     (definita in `progetto.md`);
  5. l'utente ha confermato l'ultima revisione d'impegno.

Ogni criterio non soddisfatto deve avere una voce di backlog o una domanda U
che lo chiude: se manca, creala. Quando valgono i criteri 1–4, scrivi la
revisione d'impegno «proposta LCA» e ferma il ciclo. Dopo LCA le nuove
questioni vanno nella sezione «Dopo LCA» di `stato.md` e non bloccano
l'implementazione.

**Ingresso dopo LCA.** Ogni voce nuova dichiara nel testo quali P, D o
prove tocca («Tocca: …»). Se non ne contraddice nessuna va in «Dopo LCA».
Se ne contraddice una, non va in «Dopo LCA»: o diventa di priorità A e
riapre LCA, oppure entra in un **incremento** con i suoi traguardi (LCO e
LCA con gli stessi criteri, limitati alle voci dell'incremento), registrati
in testa a `stato.md`. Un incremento si affina dopo l'implementazione del
traguardo precedente; il traguardo raggiunto resta valido per ciò che copre.

**Dopo LCA: implementazione.** L'implementazione procede per change con
OpenSpec (`openspec/`), fuori da questa skill. I due lati si toccano in
`stato.md`:

- **Piano delle change** (sezione «Implementazione»): elenco ordinato delle
  change che realizzano l'architettura, ognuna con le D e le Q che copre. Ogni
  decisione D sta in almeno una change oppure è rinviata con il motivo. Il
  piano è **coerente** quando ogni change usa solo ciò che costruiscono lei e
  le change da cui dipende, e ogni voce Q aperta sta nella change che scrive
  il codice che tocca. Si controlla quando si scrive il piano, a ogni
  revisione di coerenza e prima di proporre ogni change (regola della
  proposta in `modelli/openspec-config.yaml`). La parte meccanica (D
  coperte, voci Q citate esistenti, dipendenze verso change precedenti e
  senza cicli, nessuna change archiviata che dipende da una da fare) la fa
  lo script indicato in `progetto.md`, se c'è.
- **IOC**: ogni change del piano archiviata o rinviata dall'utente, la prova
  dall'inizio alla fine ripetuta sul prodotto, conferma dell'utente.
- Una change che incontra un'incertezza tecnica apre una voce in «Dopo LCA»
  che nomina la change e chiede un'iterazione (`/spirale <voce>`): passi di
  sempre, e il design della change cita l'`ESITO.md`.

Questa skill **non scrive** in `openspec/` né nel codice del prodotto. Legge
`openspec/specs/` come comportamento esistente quando affina un incremento,
allo stesso titolo del riferimento.

## Iterazione

### 0. Avvio

1. Leggi `progetto.md`.
2. Se `stato.md` non esiste, **inizializza**: crea `stato.md`, `parita.md` e
   `diario.md` dai modelli; metti nel backlog ogni punto **[da verificare]** e
   ogni questione aperta della specifica, con `P` e `I` stimati; aggiungi una
   voce «Inventario funzionale: <area>» per ogni area del riferimento, se
   `riferimento.md` è compilato; valuta LCO e, se mancano le condizioni di
   successo, proponile come domanda U. Questa è l'iterazione: registra nel
   diario e chiudi (passo 7).
3. Git: lavora sul ramo di lavoro (crealo dal ramo principale se manca). Se
   l'albero di lavoro è sporco per modifiche non tue, fermati e segnalalo.
4. Integra i messaggi arrivati da altre sessioni (vedi «Più sessioni»).
5. Leggi `stato.md`, le ultime 3 voci del diario e le sezioni pertinenti della
   specifica. Non rileggere l'intera specifica se non serve.

### 1. Scelta della questione

Se l'iterazione è la quinta dall'ultima revisione, o se l'argomento la chiede
(`/spirale revisione di coerenza`), fai una **revisione di coerenza** (sotto)
invece di una questione.

Se LCA è confermato e in `stato.md` manca il piano delle change, l'iterazione
è scriverlo (senza prototipo): ordina le change per dipendenza, verifica che
ogni D sia coperta o rinviata, registra nel diario e chiudi (passo 7).

Altrimenti prendi dal backlog la voce `aperta` con priorità più alta. Ogni voce
porta l'**esposizione al rischio** `RE = P × I`, stimata quando nasce e rivista
a ogni revisione di coerenza:

- `P` (1–3): probabilità che l'ipotesi sia falsa o la scelta sbagliata
  (1 = fonti concordi o già provato, 3 = nessuna evidenza);
- `I` (1–3): impatto sulla specifica se lo è (1 = una riga, 2 = una sezione,
  3 = architettura, principi o più decisioni D).

Priorità: **A** se la voce blocca altre voci o un criterio LCA, oppure
`RE ≥ 6`; **B** se `RE` è 3 o 4; **C** se `RE ≤ 2`. A parità di priorità
scegli la voce più economica da provare. Il lavoro è proporzionato al rischio:
una voce C si chiude con una ricerca o un'annotazione, senza prototipo.

Salta le voci che richiedono una decisione dell'utente o risorse assenti (GPU,
credenziali non configurate, istanza non raggiungibile): marcale `bloccata` con
il motivo e passa alla successiva.

### 2. Tipo di iterazione

Classifica la voce; procedi solo con i passi che servono. I tipi si possono
combinare (ricerca e prototipo è il caso più frequente); il criterio resta uno.

| Tipo | Quando | Esito |
|---|---|---|
| **Inventario** | capire cosa fa il riferimento in un'area | righe in `parita.md`; le lacune della specifica diventano voci di backlog |
| **Ricerca** | scegliere tra tecnologie o approcci | confronto con fonti, scelta motivata, eventuale voce di prototipo |
| **Prototipo** | verificare un'ipotesi tecnica | codice eseguito, misure, verdetto |
| **Differenziale** | verificare che un comportamento replichi il riferimento | stesso input su riferimento e prototipo, confronto degli output |

Prima di lavorare, per ogni tipo, scrivi in `prototipi/NNN-slug/ESITO.md`
(modello in `modelli/esito.md`) **domanda, ipotesi e criterio di successo
misurabile**. Il criterio non si cambia dopo aver visto i risultati.

### 3. Studio del riferimento (se pertinente)

Leggi `riferimento.md` e **rispetta i suoi limiti**. In ogni caso:

- le **istanze operative sono in sola lettura**: nessuna scrittura, nessun
  comando che modifichi stato, nessun carico pesante; preferisci metadati,
  schemi, configurazioni, log e query aggregate;
- **nessun dato reale nel repository**: solo schemi, conteggi, distribuzioni,
  esempi sintetici; clienti e istanze solo con i nomi anonimi di `progetto.md`;
- per una base di codice estesa delega la lettura a un agente `Explore` con
  domande precise («come calcola X, quali tabelle tocca, quali casi limite
  gestisce») e annota `file:riga` nelle conclusioni;
- descrivi il **comportamento** (cosa fa, con quali regole), non
  l'implementazione: si replica la funzione, non il codice.

### 4. Ricerca su internet (se pertinente)

Carica `WebSearch` e `WebFetch` con ToolSearch se sono differiti. Per ricerche
ampie delega a un agente `general-purpose` chiedendo una tabella di confronto
con fonti, così nel tuo contesto resta solo la conclusione.

- Fonti primarie prima di tutto: documentazione ufficiale, note di rilascio,
  changelog, issue del progetto. Blog e confronti solo come indizi.
- Verifica **versione stabile attuale e data di rilascio**, stato di
  manutenzione, licenza.
- Cerca sempre l'alternativa **più semplice** («serve davvero un componente in
  più?») e la più recente che stia guadagnando adozione.
- **Riservatezza**: nelle query solo termini tecnologici generici. Mai nomi,
  codice, schemi o dati del riferimento o dei clienti.
- Annota ogni fonte con URL e data di consultazione.

Decidi con `criteri.md`.

### 5. Prototipo (se pertinente)

- **Minimo**: dimostra una sola cosa. Niente struttura definitiva, astrazioni
  o test oltre alla verifica stessa.
- **Riproducibile**: versioni fissate ed esatte annotate nell'esito, dati
  sintetici generati con seme fisso, un comando unico per rieseguire (`run.sh`
  o la riga indicata in `ESITO.md`). Strumenti e ambiente in `progetto.md`.
- **Servizi esterni** in container definiti nella cartella del prototipo. A
  fine iterazione non resta nulla in esecuzione.
- **Tempo limitato**: al massimo 3 approcci diversi. Se nessuno funziona il
  verdetto è `non concluso` con il motivo: è un risultato valido.
- File di dati e output pesanti in `.gitignore`. Nessuna operazione distruttiva
  fuori da `prototipi/` e dalla scratchpad.
- **LLM nella prova**: a pagamento solo se l'utente l'ha autorizzato in questa
  sessione (modelli e tetti in `progetto.md`). Il tetto lo impone il codice,
  non il prompt; la chiave passa al solo processo, mai stampata, salvata o
  scritta nei log, e dopo la prova si verifica che non compaia in nessun file.
  Verso qualunque modello solo dati sintetici. Registra ogni input degli
  strumenti (SQL compreso): senza, un errore del modello non si può spiegare.
  Il costo effettivo va nell'esito.

### 6. Verdetto

Raccogli l'output reale (comandi e risultati, accorciati ma non riscritti) e
assegna un verdetto contro il criterio scritto prima: `confermata`, `smentita`,
`parziale`, `non concluso`.

**Verifica indipendente.** Chi scrive il criterio, esegue e giudica è lo
stesso agente: sui verdetti che pesano serve una seconda lettura. È
obbligatoria quando la voce ha `I = 3`, quando il verdetto rivede una
decisione D esistente e quando tocca un principio; è facoltativa negli altri
casi. Lancia un sottoagente nuovo dandogli `ESITO.md` fino a «Risultati»
compreso, il codice e l'output, **non il tuo verdetto**. Chiedigli se il
criterio è stato rispettato alla lettera, se l'output lo sostiene, quale
verdetto ne segue e quali difetti ha la prova. Annota in `ESITO.md`, sezione
«Verifica indipendente», il verdetto del revisore, se è concorde e come hai
risolto un disaccordo. Un disaccordo non risolto porta il verdetto a
`parziale`.

### 7. Aggiornamento della specifica e chiusura

Aggiornare la specifica è il passo che conta: un'iterazione che non la cambia
non ha prodotto nulla. Modifiche chirurgiche:

- **[da verificare]** diventa **[verificato: P-NNN]**, oppure
  **[documentato: fonte]** se la verifica è solo documentale, oppure il nuovo
  testo corretto dall'evidenza;
- un'ipotesi smentita si riscrive con l'alternativa scelta: il testo obsoleto
  non resta accanto al nuovo;
- una nuova scelta tecnica è una riga nel registro delle decisioni (`D<n>`,
  decisione, perché, rimando a `P-NNN`); una decisione rivista aggiorna la sua
  riga, e il diario dice cosa è cambiato e perché;
- le nuove questioni vanno nella specifica e nel backlog, con `P` e `I`;
- lo stato in testa («bozza N», data) si aggiorna a ogni modifica.

**Limiti dell'autonomia.** Decidi da solo le scelte **tecniche** (librerie,
formati, protocolli, configurazioni, struttura). Non cambiare da solo **scopo,
principi, fuori ambito** né i requisiti funzionali del riferimento: se
l'evidenza li mette in discussione, aggiungi una domanda U in `stato.md` con
la tua raccomandazione e la scelta provvisoria che adotti nel frattempo,
marcata **[provvisorio: in attesa di decisione]** nella specifica.

Poi chiudi:

1. `stato.md`: stato della voce (`chiusa`, `bloccata`, `non conclusa`), nuove
   voci, contatore delle iterazioni e di quelle senza progressi (azzeralo se
   la specifica è migliorata), traguardi se sono cambiati.
2. `diario.md`: una voce in coda (modello in `modelli/diario.md`).
3. Passi di chiusura aggiuntivi di `progetto.md`.
4. `git status --short`: devono esserci tutti i file attesi, specifica
   compresa se il diario dice di averla cambiata. Se uno script di modifica è
   fallito, correggi prima di committare.
5. Un **unico commit** sul ramo di lavoro con tutta l'iterazione:
   `affinamento P-NNN: <questione> → <verdetto>` e un corpo breve con le
   modifiche alla specifica. Nessuna riga di attribuzione. Nessun push.
6. Rispondi con 3–5 righe: questione, verdetto, cosa cambia nella specifica,
   prossima voce.

## Revisione di coerenza e revisione d'impegno

Ogni 5 iterazioni, al posto di una questione:

1. **Coerenza**: rileggi l'intera specifica, togli i componenti che le evidenze
   hanno reso superflui, riconcilia le contraddizioni, riallinea decisioni e
   questioni aperte. Semplificare vale quanto aggiungere.
2. **Piano delle change** (dopo LCA): ricontrolla che il piano sia coerente
   («Dopo LCA: implementazione»), con lo script di `progetto.md` se c'è;
   correggi dipendenze e assegnazioni delle voci Q e annota nel diario cosa è
   cambiato.
3. **Rischio**: rivedi `P`, `I` e le priorità delle voci aperte.
4. **Traguardi**: rivaluta LCO e i criteri LCA; ogni criterio non soddisfatto
   ha una voce o una domanda U.
5. **Revisione d'impegno**: scrivi `revisioni/R<NN>.md` (modello in
   `modelli/revisione.md`), una pagina per l'utente. In `stato.md` la riga
   «Ultima revisione d'impegno confermata» la aggiorna l'utente, o tu quando
   conferma in questa sessione.

Al più una revisione d'impegno può restare in attesa: se arriva il momento di
scriverne una nuova e la precedente non è confermata, **non scriverla**, ferma
il ciclo e chiedi la conferma. Una revisione in attesa non ferma le iterazioni
normali.

## Più sessioni

Un'altra sessione può fare da regia con l'utente e mandare messaggi a questa.

- Integra ogni messaggio all'inizio dell'iterazione successiva, nel suo commit:
  nuove voci di backlog con `P` e `I` stimati da te.
- Una **decisione dell'utente riferita** da un'altra sessione si registra come
  domanda U «riferita», con la scelta adottata come provvisoria finché l'utente
  non la conferma in questa sessione.
- **Spese e credenziali** non si autorizzano per messaggio: la voce resta
  `bloccata` finché l'utente non conferma qui.
- Non toccare i file non tracciati o modificati che non sono tuoi.

## Arresto del ciclo

Fermati (in un `/loop`: `ScheduleWakeup` con `stop: true`) quando:

- i criteri LCA 1–4 sono soddisfatti: scrivi la revisione d'impegno «proposta
  LCA» e proponi il passaggio all'implementazione;
- nessuna voce del backlog è `aperta`;
- è il momento di una revisione d'impegno e la precedente non è confermata;
- 3 iterazioni consecutive non hanno migliorato la specifica;
- un problema richiede l'utente per proseguire su tutto (riferimento non
  configurato, ramo in conflitto, disco pieno).

All'arresto aggiorna la nota di passaggio (`HANDOFF.md`: stato, domande in
attesa, cosa non è mergiato, comandi per riprendere)
e presenta all'utente le **domande in attesa**, ognuna con la tua
raccomandazione, e l'eventuale revisione d'impegno da confermare.
