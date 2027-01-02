---
name: spirale
description: Esegue UNA iterazione autonoma di affinamento della specifica del progetto - sceglie la questione aperta a rischio più alto, studia il software di riferimento, cerca su internet le tecnologie attuali, costruisce un piccolo prototipo mirato, misura e aggiorna la specifica con le evidenze, fino al traguardo che la rende pronta per l'implementazione. Pensata per girare in ciclo senza intervento umano. Usare quando l'utente chiede di affinare, verificare o far evolvere la specifica tramite prototipi o ricerca.
argument-hint: "[questione o tema su cui concentrarsi, facoltativo]"
---

# Spirale: progettare per evidenze

Metodo versione 1.22, 2027-01-01.

Ogni invocazione esegue **una sola iterazione** completa di una spirale
guidata dal rischio: si affronta la questione più rischiosa, la si risolve
con un'evidenza, si aggiorna la specifica e si lascia il repository coerente,
così il ciclo si può interrompere e riprendere in qualunque momento. La
spirale non affina all'infinito: finisce al traguardo LCA.

- Non fare domande all'utente durante l'iterazione. Le scelte tecniche le
  prendi tu; quelle di prodotto le registri come domande U e prosegui con
  una scelta provvisoria.
- Argomento facoltativo `$ARGUMENTS`: se c'è, lavora sulla questione del
  backlog che gli corrisponde (o aggiungila) invece di quella a priorità
  massima.
- Scrivi ogni artefatto (specifica, stato, diario, esiti) nella lingua che
  il progetto usa già.
- Questa skill **non scrive** in `openspec/` né nel codice del prodotto.
  Legge `openspec/specs/` come comportamento esistente quando affina un
  incremento, allo stesso titolo del riferimento.

## File

**Tutto ciò che è specifico del progetto sta in `progetto.md`**: percorsi,
ramo, riservatezza, ambiente, spese, harness, modelli, passi di chiusura.
Leggilo a ogni avvio; se dice altro, vale lui. Vale il primo che trovi:
accanto a `stato.md` (`docs/affinamento*/`), in `.claude/skills/spirale/`
del progetto, accanto a questo file. Lo stesso per `criteri.md`.

Nel suo **profilo** una riga «no» spegne le regole di quella
caratteristica; senza la sezione valgono tutte.

| File | Ruolo |
|---|---|
| la specifica | **il prodotto del ciclo**: scopo, principi, architettura, decisioni, questioni aperte, fuori ambito |
| `riferimento.md` | dove sono sorgenti e istanze del software di riferimento e cosa è permesso fare (lo compila l'utente) |
| `stato.md` | traguardi, backlog con il rischio, domande per l'utente, contatori |
| `stato-archivio.md` | voci chiuse e domande decise tolte da `stato.md` |
| `diario.md` | una voce per iterazione o evento, solo in coda, mai riscritta; tiene le ultime voci |
| `diario/AAAA-MM.md` | le voci più vecchie del diario, spostate lì senza modifiche |
| `parita.md` | inventario funzionale del riferimento e copertura nella specifica; dopo LCA anche nel prodotto |
| `revisioni/R<NN>.md` | revisioni d'impegno per l'utente |
| `prototipi/NNN-slug/` | codice del prototipo ed `ESITO.md` |
| `openspec/` | dopo LCA: change e specifiche di comportamento del prodotto |

Il resto della procedura sta in file accanto a questo. Leggi ciascuno quando
vale la sua condizione, non a ogni avvio; le loro regole valgono quanto
queste.

| File | Leggilo |
|---|---|
| `dopo-lca.md` | quando LCA è confermato: a ogni iterazione e a ogni evento |
| `revisioni.md` | quando l'iterazione è una revisione di coerenza; quando l'utente conferma una revisione d'impegno |
| `banco.md` | prima di scrivere il criterio di una prova che misura su un banco o sul codice del prodotto, ha casi di taratura e di verifica o un esaminatore, o non è deterministica; e, se il profilo non dice no, di una prova che usa un seme o chiama un LLM |
| `deleghe.md` | prima di lanciare un sottoagente, revisore compreso: livelli, consegna, limite di passi, controllo a campione, registrazione. Il giudizio resta a te; un revisore non usa mai un modello inferiore al tuo |
| `due-modi.md` | se il profilo dichiara i due modi di lavoro: all'avvio; prima di aprire un ciclo di miglioramento |
| `sessioni.md` | se il profilo dichiara più sessioni sullo stesso repository: all'avvio |
| `criteri.md` | quando l'iterazione comporta una scelta tecnologica |

I modelli dei file sono in `modelli/`, anche per `riferimento.md` e per una
specifica iniziale.

**Notazione.** Un simbolo, un significato. `Q<n>` voce
di backlog; `U<n>` domanda per l'utente; `D<n>` decisione, una riga del
registro delle decisioni; `CS<n>` condizione di successo; `P-NNN`
prototipo o prova, in `prototipi/NNN-slug/`; `P<n>` principio della
specifica; `R<NN>` revisione d'impegno; `A`, `B`, `C` priorità di una
voce. Nel backlog `Prob.`, `Imp.` e `RE` sono la probabilità, l'impatto e
l'esposizione al rischio di una voce (passo 1); i suoi tipi sono `inv`
inventario, `ric` ricerca, `pro` prototipo, `dif` differenziale, uniti
da `+`. Un backlog con i nomi di colonna precedenti e i tipi di una
lettera resta valido così com'è.

## Traguardi

Registrati in testa a `stato.md` e rivalutati a ogni revisione di coerenza.

**LCO, obiettivi**: scopo, principi, fuori ambito e **condizioni di
successo** confermati dall'utente.

- Le condizioni di successo dicono cosa deve essere vero perché il progetto
  riesca per ciascuno stakeholder. Sono numerate (`CS1`, `CS2`…) e nella
  specifica portano la loro misura. Se la specifica non le ha, proponile
  come domanda U con una bozza provvisoria.
- Se il profilo dichiara un'interfaccia utente, almeno una riguarda l'uso: è
  una voce di backlog con il suo `RE`, e il prototipo d'interfaccia si fa
  solo se il rischio lo giustifica.
- A LCA ogni condizione di successo ha un test, un banco o una prova
  `P-NNN`, oppure un rischio accettato; lo script di controllo lo verifica.

**LCA, architettura**: la specifica è pronta per l'implementazione quando
valgono tutte:

1. nessuna voce aperta di priorità A;
2. nessun **[da verificare]** nelle sezioni di architettura senza una voce
   di backlog o un rischio accettato;
3. ogni decisione D è coperta da un prototipo, da una fonte o da una
   decisione dell'utente; una D nata dentro una change, dai test di quella
   change archiviata;
4. almeno una prova dall'inizio alla fine con il modello di produzione, come
   la definisce `progetto.md` (banco, casi, ripetizioni per modello, soglia
   di ammissione, dati o semi di taratura e di verifica), con verdetto
   `confermata`, o `parziale` se ogni punto fallito è un rischio accettato;
   e almeno una verifica su dati non usati per tarare, o una prova reale,
   oppure un rischio accettato. Una prova su un banco più piccolo di quello
   di una condizione di successo è un rischio accettato. Un verdetto con un
   limite di portata (passo 6) vale `parziale`;
5. l'utente ha confermato l'ultima revisione d'impegno.

- Ogni criterio non soddisfatto deve avere una voce di backlog o una domanda
  U che lo chiude: se manca, creala.
- Un **rischio accettato** è una riga di «Rischi accettati» in `stato.md`,
  scritta solo dopo la risposta dell'utente: citarlo in una revisione non
  basta.
- Quando valgono i criteri 1–4, scrivi la revisione d'impegno «proposta
  LCA» e ferma il ciclo.
- Dopo LCA l'implementazione procede per change con OpenSpec, fuori da
  questa skill, fin dove lo consente `progetto.md`. Le nuove questioni vanno
  nella sezione «Dopo LCA» di `stato.md` e non bloccano l'implementazione.
  Le regole di quel tratto sono in `dopo-lca.md`.

**Eventi fuori iterazione**: una decisione dell'utente, la conferma di una
revisione, l'archiviazione di una change, una correzione del piano.

- Un evento è una voce «evento» nel diario con «Tocca: …»; D, U e piano si
  aggiornano; il contatore delle iterazioni resta invariato.
- Una decisione che vincola solo l'implementazione aggiorna la sua D.
  Diventa incremento o riapre LCA solo se tocca un principio, lo scopo o una
  prova già fatta.
- Ciò che entra nella specifica, anche da eventi e change, porta il
  marcatore: `[da verificare]` con una voce, o la fonte.
- L'evento di una change archiviata elenca le scelte provvisorie che ha
  implementato (le U ancora aperte): vanno per prime nella revisione
  d'impegno successiva.
- La nota di passaggio si riscrive, non si accresce: i dettagli delle change
  restano nel diario.

## Iterazione

### 0. Avvio

1. Leggi `progetto.md` e lancia lo script di controllo con `--contesto`: la
   riga «da leggere:» elenca le parti da leggere ora (`dopo-lca.md` se LCA è
   confermato). Leggile insieme, nella stessa richiesta.
2. Se `stato.md` non esiste, **inizializza**, e questa è tutta
   l'iterazione: crea `stato.md` e `diario.md` dai modelli, `parita.md` se
   il profilo dichiara un riferimento, `semi.md` se dichiara un banco
   generato da semi;
   metti nel backlog ogni punto **[da verificare]** e ogni questione aperta
   della specifica, con `Prob.` e `Imp.` stimati; se il profilo dichiara un
   riferimento e `riferimento.md` è compilato, aggiungi una voce
   «Inventario funzionale: <area>» per ogni area del riferimento; valuta
   LCO e, se mancano le condizioni di successo, proponile come domanda U.
   Registra nel diario e chiudi (passo 7).
3. Git: lavora sul ramo di lavoro (crealo dal ramo principale se manca). Se
   l'albero di lavoro è sporco per modifiche non tue, fermati e segnalalo.
   Non toccare i file non tracciati o modificati che non sono tuoi.
4. Se il profilo dichiara più sessioni, integra i messaggi arrivati da altre
   sessioni (`sessioni.md`).
5. Leggi ciò che serve all'iterazione, per ID.

**Letture per ID.** Ogni file letto per intero si paga di nuovo a ogni
iterazione e in ogni sottoagente.

- Lo script di controllo con `--contesto` stampa l'avvio: parti da leggere,
  contatori, traguardi, voci aperte per priorità, domande non decise, change
  non archiviate, ultime voci del diario, ciascuna con `file:riga`.
- Scelta la voce, `--contesto <ID …>` (Q, D, U, CS, P-NNN) dà la sua riga e
  ogni riga di stato, archivio, specifica e diario che la cita. Leggi
  quelle righe, le ultime 3 voci del diario e le sezioni della specifica a
  cui rimandano (`grep -n '^#'` per i titoli, poi l'intervallo di righe).
- Mai per intero: `stato-archivio.md`, i file per mese del diario e le
  change archiviate (solo per ID o per nome); la specifica (solo alla
  revisione di coerenza, dove la lettura può andare a un revisore);
  `stato.md`, se l'iterazione non ne riscrive la struttura (una revisione
  di coerenza, il piano delle change).
- Ogni richiesta rilegge tutto il contesto: lancia insieme le letture di un
  passo, e chiedi a uno script di contare o cercare invece di aprire i file
  uno per uno.

### 1. Scelta della questione

| Se | L'iterazione è |
|---|---|
| è la quinta iterazione dall'ultima revisione; o, dopo LCA, il contatore «Change archiviate dall'ultima revisione di coerenza» è arrivato a cinque; o l'argomento la chiede (`/spirale revisione di coerenza`) | una **revisione di coerenza** (leggi `revisioni.md`) |
| LCA è confermato e in `stato.md` manca il piano delle change | scrivere il piano, senza prototipo: ordina le change per dipendenza, verifica che ogni D sia coperta o rinviata, registra nel diario e chiudi (passo 7) |
| altrimenti | la voce `aperta` del backlog con priorità più alta |

Un'iterazione mirata (`/spirale <voce>`) rimanda di una sola iterazione la
revisione contata sulle iterazioni; quella contata sulle change non si
rimanda.

Ogni voce porta l'**esposizione al rischio** `RE = Prob. × Imp.`, stimata
quando nasce e rivista a ogni revisione di coerenza:

- `Prob.` (1–3): probabilità che l'ipotesi sia falsa o la scelta sbagliata
  (1 = fonti concordi o già provato, 3 = nessuna evidenza);
- `Imp.` (1–3): impatto sulla specifica se lo è (1 = una riga, 2 = una
  sezione, 3 = architettura, principi o più decisioni D).

| Priorità | Quando | Lavoro, proporzionato al rischio |
|---|---|---|
| **A** | la voce blocca altre voci o un criterio LCA, oppure `RE ≥ 6` | i passi che le servono (passo 2) |
| **B** | `RE` è 3 o 4 | si chiude solo con un'evidenza, o si rinvia con il motivo |
| **C** | `RE ≤ 2` | si chiude con una ricerca o un'annotazione, senza prototipo |

A parità di priorità scegli la voce più economica da provare. Salta le voci
che richiedono una decisione dell'utente o risorse assenti (GPU, credenziali
non configurate, istanza non raggiungibile): marcale `bloccata` con il
motivo e passa alla successiva.

### 2. Tipo e criterio

Classifica la voce e procedi solo con i passi che servono. I tipi si possono
combinare (ricerca e prototipo è il caso più frequente); il criterio resta
uno.

| Tipo | Quando | Esito |
|---|---|---|
| **Inventario** | capire cosa fa il riferimento in un'area | righe in `parita.md`; le lacune della specifica diventano voci di backlog |
| **Ricerca** | scegliere tra tecnologie o approcci | confronto con fonti, scelta motivata, eventuale voce di prototipo |
| **Prototipo** | verificare un'ipotesi tecnica | codice eseguito, misure, verdetto |
| **Differenziale** | verificare che un comportamento replichi il riferimento | stesso input su riferimento e prototipo, confronto degli output |

**Il criterio prima del lavoro.** Prima di lavorare, per ogni tipo, scrivi
in `prototipi/NNN-slug/ESITO.md` (modello in `modelli/esito.md`) la domanda,
l'ipotesi e il criterio di successo.

- Il criterio è fatto di punti numerati e misurabili, con i dati per stimare
  (taratura) e quelli per controllare (verifica). Un controllo sui dati di
  taratura è «in campione» e non conta per i traguardi.
- Il criterio non si cambia dopo aver visto i risultati; un punto ambiguo
  vale nella lettura più severa.
- Un criterio tratto da una condizione di successo deve prima passare sulla
  fonte di riferimento e fallire su un modello palesemente sbagliato; se
  no, domanda U.
- Se la prova misura su un banco o sul codice del prodotto, ha casi di
  taratura e di verifica o un esaminatore, o non è deterministica, oppure
  se usa un seme o chiama un LLM (a meno che il profilo dica no), leggi
  prima `banco.md`: prova pilota, taratura e verifica separate anche per
  casi ed esaminatore, banco fedele al prodotto, semi e casi che si
  consumano, LLM nella prova, misure ripetute.

**Revisione del criterio.** Un difetto del criterio trovato a prova fatta
costa una ripetizione. Quando la prova conta per un traguardo (LCA 4, IOC,
la misura di una condizione di successo) o la voce è di priorità A o ha
`Imp.` = 3:

- prima di eseguire lancia un sottoagente nuovo, con un modello non
  inferiore al tuo (`deleghe.md`), con `ESITO.md` fino al criterio;
- chiedigli che cosa farebbe passare a torto il criterio: un controllo che
  non può fallire, casi di verifica già usati per tarare, un esaminatore
  cambiato, un campione troppo piccolo per la soglia;
- correggi il criterio prima di eseguire, oppure scrivi il limite nella
  riga «Portata» del verdetto; annota in `ESITO.md` che cosa ha trovato.

Dopo la prima esecuzione che conta il criterio non si tocca più.

### 3. Studio del riferimento (se pertinente)

Questo passo, `parita.md` e i tipi `inv` e `dif` valgono solo se il
profilo dichiara un riferimento da replicare.

Leggi `riferimento.md` e **rispetta i suoi limiti**. In ogni caso:

- le **istanze operative sono in sola lettura**: nessuna scrittura, nessun
  comando che modifichi stato, nessun carico pesante; preferisci metadati,
  schemi, configurazioni, log e query aggregate;
- **nessun dato reale nel repository**: solo schemi, conteggi,
  distribuzioni, esempi sintetici; clienti e istanze solo con i nomi anonimi
  di `progetto.md`;
- descrivi il **comportamento** (cosa fa, con quali regole), non
  l'implementazione: si replica la funzione, non il codice;
- per una base di codice estesa delega la lettura a un sottoagente di
  ricerca in sola lettura con domande precise («come calcola X, quali
  tabelle tocca, quali casi limite gestisce») e annota `file:riga` nelle
  conclusioni (livello di modello in `deleghe.md`).

### 4. Ricerca su internet (se pertinente)

Gli strumenti web sono quelli dell'harness (`progetto.md`, «Harness»):
caricali se li carica a richiesta. Decidi con `criteri.md`.

- Fonti primarie prima di tutto: documentazione ufficiale, note di rilascio,
  changelog, issue del progetto. Blog e confronti solo come indizi.
- Verifica **versione stabile attuale e data di rilascio**, stato di
  manutenzione, licenza.
- Cerca sempre l'alternativa **più semplice** («serve davvero un componente
  in più?») e la più recente che stia guadagnando adozione.
- **Riservatezza**: nelle query solo termini tecnologici generici. Mai nomi,
  codice, schemi o dati del riferimento o dei clienti.
- Annota ogni fonte con URL e data di consultazione.
- Per ricerche ampie delega a un sottoagente generico chiedendo una tabella
  di confronto con fonti, così nel tuo contesto resta solo la conclusione
  (livello di modello in `deleghe.md`).

### 5. Prototipo (se pertinente)

- **Minimo**: dimostra una sola cosa. Niente struttura definitiva,
  astrazioni o test oltre alla verifica stessa.
- **Riproducibile**: versioni fissate ed esatte annotate nell'esito, dati
  sintetici generati con seme fisso, un comando unico per rieseguire
  (`run.sh` o la riga indicata in `ESITO.md`). Strumenti e ambiente sono in
  `progetto.md`. Un pacchetto che non si installa non si sostituisce con un
  nome simile (`criteri.md`).
- **Tempo limitato**: al massimo 3 approcci diversi. Se nessuno funziona il
  verdetto è `non concluso` con il motivo: è un risultato valido.
- **Servizi esterni** in container definiti nella cartella del prototipo. A
  fine iterazione non resta nulla in esecuzione.
- **Output pesanti** e file di dati vanno in `.gitignore`: l'esito tiene il
  comando che li rigenera, la loro impronta e l'estratto che decide ogni
  punto; un output che costa rigenerare si tiene compresso. Lo script di
  controllo avvisa sui file versionati oltre 500 KB.
- Nessuna operazione distruttiva fuori da `prototipi/` e dalla scratchpad.
- **Un LLM a pagamento** solo se l'utente l'ha autorizzato in questa
  sessione; le regole sono in `banco.md`.
- **Delega**: a criterio scritto, scrittura ed esecuzione di un prototipo
  lungo possono andare a un sottoagente di livello inferiore (`deleghe.md`).
  Restituisce comando unico e output reale; il verdetto lo dai tu.

### 6. Verdetto

Raccogli l'output reale (comandi e risultati, accorciati ma non riscritti)
e dai a ogni punto del criterio sì o no.

Il verdetto è `confermata` solo se tutti i punti sono sì, `smentita`,
`parziale` (elenca i punti falliti: ognuno diventa una voce Q o un rischio
accettato) o `non concluso`. Un criterio reinterpretato dopo aver visto i
dati si dichiara e porta il verdetto al più a `parziale`.

**Verifica indipendente.** Chi scrive il criterio, esegue e giudica è lo
stesso agente: sui verdetti che pesano serve una seconda lettura. È
obbligatoria quando vale una di queste, facoltativa negli altri casi:

- la voce ha `Imp.` = 3;
- il verdetto rivede una decisione D o ne fonda una a senso unico (`criteri.md`), o tocca un principio;
- il verdetto è `smentita`;
- il verdetto apre una voce di priorità A o sposta una change nel piano.

Come:

1. Scrivi in `ESITO.md` il tuo «Verdetto prima della verifica».
2. Lancia un sottoagente nuovo, con un modello non inferiore al tuo. Per
   `Imp.` = 3 il revisore è un umano o un modello di un'altra famiglia, se
   `progetto.md` ne indica uno.
3. Dagli `ESITO.md` fino a «Risultati» compreso con la colonna esito vuota,
   il codice e l'output, **non il tuo verdetto**.
4. Chiedigli quale verdetto segue dall'output, il difetto che lo
   rovescerebbe (caso non provato, controllo che non può fallire), cercato
   eseguendo il codice e non solo leggendolo, e che cosa il verdetto, anche
   se giusto alla lettera, non dimostra.
5. Annota in `ESITO.md`, sezione «Verifica indipendente», il verdetto del
   revisore, i difetti trovati, cosa è cambiato e come hai risolto un
   disaccordo. Un disaccordo non risolto porta il verdetto a `parziale`.

**Portata del verdetto.** I difetti che il revisore trova sono di due
specie:

| Difetto | Che cos'è | Che cosa fai |
|---|---|---|
| **conteggio** | un numero sbagliato, uno script che controlla meno di quanto dichiara | lo correggi e lo annoti |
| **portata** | la prova dimostra meno di quanto chiede la domanda: stessi casi per tarare e per verificare, esaminatore cambiato, correzioni provate fuori dal prodotto, campione al limite della soglia | ripeti la misura togliendolo, oppure lo scrivi nella riga «Portata» del verdetto e apri la voce Q che lo chiude |

Un revisore concorde non basta: un verdetto con un limite di portata, per un
traguardo o per la misura di una condizione di successo, vale `parziale`
finché la voce non è chiusa o l'utente non accetta il rischio.

### 7. Aggiornamento della specifica e chiusura

Aggiornare la specifica è il passo che conta: un'iterazione che non la
cambia non ha prodotto nulla. Modifiche chirurgiche:

- **[da verificare]** diventa **[verificato: P-NNN]**, oppure
  **[documentato: fonte]** se la verifica è solo documentale, oppure il
  nuovo testo corretto dall'evidenza;
- un'ipotesi smentita si riscrive con l'alternativa scelta: il testo
  obsoleto non resta accanto al nuovo;
- una nuova scelta tecnica è una riga nel registro delle decisioni (`D<n>`,
  decisione, perché, rimando a `P-NNN`); una decisione rivista aggiorna la
  sua riga, e il diario dice cosa è cambiato e perché;
- le nuove questioni vanno nella specifica e nel backlog, con `Prob.` e
  `Imp.`;
- lo stato in testa («bozza N», data) si aggiorna a ogni modifica.

**Limiti dell'autonomia.** Decidi da solo le scelte **tecniche** (librerie,
formati, protocolli, configurazioni, struttura). Non cambiare da solo
**scopo, principi, fuori ambito** né i requisiti funzionali del riferimento:
se l'evidenza li mette in discussione, aggiungi una domanda U in `stato.md`
con la tua raccomandazione e la scelta provvisoria che adotti nel frattempo,
marcata **[provvisorio: in attesa di decisione]** nella specifica.

Poi chiudi:

1. `stato.md`: stato della voce (`chiusa`, `bloccata`, `non conclusa`, o
   `rinviata` con il motivo), nuove voci, contatore delle iterazioni e di
   quelle senza progressi (azzeralo se la specifica è migliorata), traguardi
   se sono cambiati; se l'iterazione è una revisione di coerenza, azzera il
   contatore delle change archiviate. Aggiorna il registro dei semi
   (`semi.md`), se la prova ne ha usato uno.
2. `diario.md`: una voce in coda (modello in `modelli/diario.md`), con la
   riga «Deleghe» se hai delegato. Entro 1500 caratteri: verdetto, che cosa
   è cambiato e i rimandi. Il dettaglio sta in `ESITO.md` o nel design
   archiviato: ogni riga la paga l'iterazione successiva.
3. I passi di chiusura aggiuntivi di `progetto.md`.
4. `git status --short`: devono esserci tutti i file attesi, specifica
   compresa se il diario dice di averla cambiata. Lancia lo script di
   controllo di `progetto.md`: se dà errori o uno script di modifica è
   fallito, correggi prima di committare. Leggi l'esito: `controllo |
   tail && git commit` committa anche se il controllo fallisce.
5. Un **unico commit** sul ramo di lavoro con tutta l'iterazione:
   `affinamento P-NNN: <questione> → <verdetto>` e un corpo breve con le
   modifiche alla specifica. L'oggetto sta in una riga di un centinaio di
   caratteri, perché il log di git si rilegge a ogni avvio: misure e
   dettagli vanno nel corpo. Nessuna riga di attribuzione. Nessun push.
6. Rispondi con 3–5 righe: questione, verdetto, cosa cambia nella
   specifica, prossima voce.

## Arresto del ciclo

Fermati (come, per il tuo harness: `progetto.md`, «Harness») quando:

1. i criteri LCA 1–4 sono soddisfatti: scrivi la revisione d'impegno
   «proposta LCA» e proponi il passaggio all'implementazione;
2. nessuna voce del backlog è `aperta` o `in corso`, e non resta nessuna
   change da costruire;
3. è il momento di una revisione d'impegno e la precedente non si può
   sostituire;
4. 3 iterazioni consecutive non hanno migliorato la specifica;
5. un problema richiede l'utente per proseguire su tutto (riferimento non
   configurato, ramo in conflitto, disco pieno).

I primi quattro li mostrano i file: `controlla.py --contesto` chiude con una
riga `STOP: <motivi>` ed esce con 3 quando ne vale uno (per una revisione
d'impegno, quando quella in attesa è la «proposta LCA» o una sostituta).
Rilancialo dopo il commit che chiude l'iterazione. Il quinto lo giudichi tu.

All'arresto aggiorna la nota di passaggio (`HANDOFF.md`: cosa non è
mergiato, comandi per riprendere; per traguardi, backlog e domande rimanda a
`stato.md` senza ricopiarli) e presenta all'utente le **domande in attesa**,
ognuna con la tua raccomandazione, e l'eventuale revisione d'impegno da
confermare.
