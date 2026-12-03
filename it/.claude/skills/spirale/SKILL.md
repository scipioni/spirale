---
name: spirale
description: Esegue UNA iterazione autonoma di affinamento della specifica del progetto - sceglie la questione aperta a rischio più alto, studia il software di riferimento, cerca su internet le tecnologie attuali, costruisce un piccolo prototipo mirato, misura e aggiorna la specifica con le evidenze, fino al traguardo che la rende pronta per l'implementazione. Pensata per girare in ciclo senza intervento umano (/loop /spirale). Usare quando l'utente chiede di affinare, verificare o far evolvere la specifica tramite prototipi o ricerca.
argument-hint: "[questione o tema su cui concentrarsi, facoltativo]"
---

# Spirale: progettare per evidenze

Metodo versione 1.5, 2026-12-03.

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

Scrivi ogni artefatto (specifica, stato, diario, esiti) nella lingua che il
progetto usa già.

## File

Questa skill è la procedura generale. **Tutto ciò che è specifico del progetto
sta in `progetto.md`** accanto a questa skill: percorsi, sezioni della
specifica, ramo, regole di riservatezza, ambiente, autorizzazioni di spesa,
modelli per compito, passi aggiuntivi di chiusura. Leggilo all'avvio di ogni iterazione; dove dice
qualcosa di diverso da qui, vale `progetto.md`.

| File | Ruolo |
|---|---|
| la specifica | **il prodotto del ciclo**: scopo, principi, architettura, decisioni `D<n>`, questioni aperte, fuori ambito |
| `riferimento.md` | dove sono sorgenti e istanze del software di riferimento e cosa è permesso fare (lo compila l'utente) |
| `stato.md` | traguardi, backlog con il rischio, domande per l'utente, contatori |
| `stato-archivio.md` | voci chiuse e domande decise tolte da `stato.md` |
| `diario.md` | una voce per iterazione o evento, solo in coda, mai riscritta |
| `parita.md` | inventario funzionale del riferimento e copertura nella specifica; dopo LCA anche nel prodotto |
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
  Se il prodotto ha un'interfaccia, almeno una riguarda l'uso: è una voce di
  backlog con il suo `RE`, e il prototipo d'interfaccia si fa solo se il
  rischio lo giustifica. Le condizioni di successo sono numerate (`CS1`,
  `CS2`…) e nella specifica portano la loro misura: a LCA ognuna ha un test,
  un banco o una prova `P-NNN`, oppure un rischio accettato; lo script di
  controllo lo verifica.
- **LCA, architettura**: la specifica è pronta per l'implementazione quando
  valgono tutte:
  1. nessuna voce aperta di priorità A;
  2. nessun **[da verificare]** nelle sezioni di architettura senza una voce
     di backlog o un rischio accettato;
  3. ogni decisione D è coperta da un prototipo, da una fonte o da una
     decisione dell'utente; una D nata dentro una change, dai test di quella
     change archiviata;
  4. almeno una prova dall'inizio alla fine con il modello di produzione
     (definita in `progetto.md`: banco, casi, ripetizioni per modello, soglia
     di ammissione, dati o semi di taratura e di verifica), con verdetto
     `confermata`, o `parziale` se ogni punto fallito è un rischio accettato;
     e almeno una verifica su dati non usati per tarare, o una prova reale,
     oppure un rischio accettato; una prova su un banco più piccolo di
     quello di una condizione di successo è un rischio accettato; il
     verdetto conta per il traguardo solo con la portata piena (passo 6):
     con un limite di portata vale `parziale`;
  5. l'utente ha confermato l'ultima revisione d'impegno.

Ogni criterio non soddisfatto deve avere una voce di backlog o una domanda U
che lo chiude: se manca, creala. Un **rischio accettato** è una riga di
«Rischi accettati» in `stato.md`, scritta solo dopo la risposta
dell'utente: citarlo in una revisione non basta. Quando valgono i criteri
1–4, scrivi la revisione d'impegno «proposta LCA» e ferma il ciclo. Dopo LCA
le nuove questioni vanno nella sezione «Dopo LCA» di `stato.md` e non
bloccano l'implementazione.

**Ingresso dopo LCA.** Ogni voce nuova dichiara nel testo quali P, D o
prove tocca («Tocca: …»). Se non ne contraddice nessuna va in «Dopo LCA».
Se ne contraddice una (per una decisione dell'utente vedi «Eventi fuori
iterazione»), non va in «Dopo LCA»: o diventa di priorità A e
riapre LCA, oppure entra in un **incremento** con i suoi traguardi (LCO e
LCA con gli stessi criteri, limitati alle voci dell'incremento), registrati
in testa a `stato.md`. Un incremento senza incertezze tecniche lo dichiara
(«nessuna voce A o B») e l'utente lo conferma: nessun traguardo è «sì» senza
i suoi criteri. Un incremento si affina dopo l'implementazione del
traguardo precedente; il traguardo raggiunto resta valido per ciò che copre.
Una voce A o B di «Dopo LCA» dice nel testo prima di quale change va chiusa
(«Prima della change N»): se quella change viene archiviata con la voce
ancora aperta, lo script di controllo dà errore.

**Dopo LCA: implementazione.** L'implementazione procede per change con
OpenSpec (`openspec/`), fuori da questa skill, fin dove lo consente
`progetto.md`. I due lati si toccano in `stato.md`:

- **Piano delle change** (sezione «Implementazione»): elenco ordinato delle
  change che realizzano l'architettura, ognuna con le D e le Q che copre. Ogni
  decisione D sta in almeno una change oppure è rinviata con il motivo; ogni
  condizione di successo sta nella change che la misura sul prodotto (la
  riga del piano cita la sua sigla, o la misura della condizione nomina la
  change o una sua voce Q), oppure è un rischio accettato. Il
  piano è **coerente** quando ogni change usa solo ciò che costruiscono lei e
  le change da cui dipende, e ogni voce Q aperta sta nella change che scrive
  il codice che tocca. Si controlla quando si scrive il piano, a ogni
  revisione di coerenza e prima di proporre ogni change (regola della
  proposta in `modelli/openspec-config.yaml`). La parte meccanica (D e condizioni di successo
  coperte, voci Q citate esistenti, dipendenze verso change precedenti e
  senza cicli, nessuna change archiviata che dipende da una da fare) la fa
  lo script di controllo indicato in `progetto.md`.
- **IOC**: ogni change del piano archiviata o rinviata dall'utente; nessuna
  voce di priorità A aperta, o un rischio accettato; la prova dall'inizio
  alla fine ripetuta sul prodotto con lo stesso banco e la stessa soglia;
  ogni condizione di successo misurata sul prodotto, o un rischio accettato;
  conferma dell'utente.
- Una change che incontra un'incertezza tecnica apre una voce in «Dopo LCA»
  che nomina la change e chiede un'iterazione (`/spirale <voce>`): passi di
  sempre, e il design della change cita l'`ESITO.md`. Anche quando la
  misura si fa sul codice della change, l'iterazione ha la sua voce nel
  diario e il suo commit, prima del commit che archivia la change.
- **La change della prova.** La change che porta la prova di un traguardo
  (IOC, o il LCA di un incremento) contiene solo la prova: banco, criterio,
  misure. Le correzioni al prodotto e i residui delle change precedenti
  stanno in una change di consolidamento che la precede. Il criterio si
  scrive a prodotto congelato, e l'`ESITO.md` annota il commit; se la prova
  fallisce, la correzione è un'altra change e la prova si ripete con dati
  di verifica nuovi. Lo script di controllo avvisa quando una change non
  ancora archiviata raccoglie più di cinque voci Q aperte: si divide.
- **Il ritmo dopo LCA lo tiene il contatore** «Change archiviate
  dall'ultima revisione di coerenza» in testa a `stato.md`: l'evento di
  archiviazione lo aumenta di uno, la revisione di coerenza lo azzera.
  Alla terza change lo script di controllo avvisa: la prossima azione è la
  revisione, prima di proporre altre change; dalla quarta dà errore.

**Eventi fuori iterazione.** Decisione dell'utente, conferma di una
revisione, archiviazione di una change, correzione del piano: voce «evento»
nel diario con «Tocca: …», D, U e piano aggiornati, contatore invariato. Una
decisione che vincola solo l'implementazione aggiorna la sua D; diventa
incremento o riapre LCA solo se tocca un principio, lo scopo o una prova
già fatta. Ciò che entra nella specifica, anche da eventi e change, porta il
marcatore: `[da verificare]` con una voce, o la fonte. L'evento di una
change archiviata elenca le scelte provvisorie che ha implementato (le U
ancora aperte): vanno per prime nella revisione d'impegno successiva. La
nota di passaggio si riscrive, non si accresce: i dettagli delle change
restano nel diario.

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

Se l'iterazione è la quinta dall'ultima revisione, o se dopo LCA il
contatore «Change archiviate dall'ultima revisione di coerenza» è arrivato
a tre, o se l'argomento la chiede (`/spirale revisione di coerenza`), fai
una **revisione di coerenza** (sotto) invece di una questione.
Un'iterazione mirata (`/spirale <voce>`) rimanda di una sola iterazione la
revisione contata sulle iterazioni; quella contata sulle change non si
rimanda.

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
una voce C si chiude con una ricerca o un'annotazione, senza prototipo; una
B solo con un'evidenza, o si rinvia con il motivo.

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
(modello in `modelli/esito.md`) **domanda, ipotesi e criterio di successo**:
punti numerati e misurabili, con i dati per stimare (taratura) e quelli per
controllare (verifica). Il criterio non si cambia dopo aver visto i
risultati; un punto ambiguo vale nella lettura più severa. Un controllo sui
dati di taratura è «in campione» e non conta per i traguardi. Un criterio
tratto da una condizione di successo deve prima passare sulla fonte di
riferimento e fallire su un modello palesemente sbagliato; se no, domanda U.

La separazione tra taratura e verifica vale anche per i **casi** e per
l'**esaminatore**. Se la misura usa gli stessi compiti su cui hai tarato e
cambia solo i dati, dichiaralo: il verdetto vale per dati nuovi, non per
compiti nuovi. Ciò che giudica (golden, persona simulata, script di
giudizio) resta lo stesso tra taratura e misura; se lo cambi, almeno una
ripetizione della misura usa l'originale.

**Revisione del criterio.** Il revisore del passo 6 arriva a prova fatta,
quando un difetto del criterio costa una ripetizione. Quando la prova conta
per un traguardo (LCA 4, IOC, la misura di una condizione di successo) o la
voce è di priorità A o ha `I = 3`, prima di eseguire lancia un sottoagente
nuovo con `ESITO.md` fino al criterio e chiedigli che cosa lo farebbe
passare a torto (con un modello non inferiore al tuo, vedi «Deleghe e
livelli di modello»): un controllo che non può fallire, casi di verifica già
usati per tarare, un esaminatore cambiato, un campione troppo piccolo per la
soglia. Correggi il criterio prima di eseguire, oppure scrivi il limite
nella riga «Portata» del verdetto; annota in `ESITO.md` che cosa ha trovato.
Dopo la prima esecuzione il criterio non si tocca più.

### 3. Studio del riferimento (se pertinente)

Leggi `riferimento.md` e **rispetta i suoi limiti**. In ogni caso:

- le **istanze operative sono in sola lettura**: nessuna scrittura, nessun
  comando che modifichi stato, nessun carico pesante; preferisci metadati,
  schemi, configurazioni, log e query aggregate;
- **nessun dato reale nel repository**: solo schemi, conteggi, distribuzioni,
  esempi sintetici; clienti e istanze solo con i nomi anonimi di `progetto.md`;
- per una base di codice estesa delega la lettura a un agente `Explore` con
  domande precise («come calcola X, quali tabelle tocca, quali casi limite
  gestisce») e annota `file:riga` nelle conclusioni; il livello di modello
  è in «Deleghe e livelli di modello»;
- descrivi il **comportamento** (cosa fa, con quali regole), non
  l'implementazione: si replica la funzione, non il codice.

### 4. Ricerca su internet (se pertinente)

Carica `WebSearch` e `WebFetch` con ToolSearch se sono differiti. Per ricerche
ampie delega a un agente `general-purpose` chiedendo una tabella di confronto
con fonti, così nel tuo contesto resta solo la conclusione (livello di
modello in «Deleghe e livelli di modello»).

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
- **Banco**: i dati di riferimento usati da più prototipi stanno in un solo
  file versionato (CSV o JSON), con una colonna taratura o verifica.
  Prototipi e test del prodotto lo leggono, non lo ricopiano. Se il banco è
  generato da un seme, i semi di taratura e di verifica sono quelli
  dichiarati in `progetto.md`, e un seme di verifica non serve mai a tarare.
  Un seme di verifica di cui hai letto la misura è consumato: per le prove
  successive vale come taratura. Il registro dei semi di `progetto.md` dice
  per ogni seme l'uso e la prova, e lo aggiorni alla chiusura.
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
- **Delega**: a criterio scritto, scrittura ed esecuzione di un prototipo
  lungo possono andare a un sottoagente di livello inferiore («Deleghe e
  livelli di modello»). Restituisce comando unico e output reale; il
  verdetto lo dai tu.

### 6. Verdetto

Raccogli l'output reale (comandi e risultati, accorciati ma non riscritti),
dai a ogni punto del criterio sì o no e assegna il verdetto: `confermata`
solo se tutti i punti sono sì, `smentita`, `parziale` (elenca i punti
falliti: ognuno diventa una voce Q o un rischio accettato), `non concluso`.
Un criterio reinterpretato dopo aver visto i dati si dichiara e porta il
verdetto al più a `parziale`.

**Verifica indipendente.** Chi scrive il criterio, esegue e giudica è lo
stesso agente: sui verdetti che pesano serve una seconda lettura. È
obbligatoria quando la voce ha `I = 3`, quando il verdetto rivede una
decisione D esistente, quando tocca un principio, quando è `smentita` e
quando apre una voce di priorità A o sposta una change nel piano; è
facoltativa negli altri casi. Prima scrivi in `ESITO.md` il tuo «Verdetto prima della verifica».
Poi lancia un sottoagente nuovo, con un modello non inferiore al tuo, dandogli `ESITO.md` fino a «Risultati»
compreso con la colonna esito vuota, il codice e l'output, **non il tuo
verdetto**. Chiedigli quale verdetto segue dall'output e il difetto che lo
rovescerebbe (caso non provato, controllo che non può fallire), e che cosa
il verdetto, anche se giusto alla lettera, non dimostra. Per `I = 3`
il revisore è un umano o un modello di un'altra famiglia, se `progetto.md`
ne indica uno. Annota in `ESITO.md`, sezione «Verifica indipendente», il
verdetto del revisore, i difetti trovati, cosa è cambiato e come hai
risolto un disaccordo. Un disaccordo non risolto porta il verdetto a
`parziale`.

**Portata del verdetto.** I difetti che il revisore trova sono di due
specie. Un difetto di **conteggio** (un numero sbagliato, uno script che
controlla meno di quanto dichiara) si corregge e si annota. Un difetto di
**portata** dice che la prova dimostra meno di quanto chiede la domanda:
stessi casi per tarare e per verificare, esaminatore cambiato, correzioni
provate fuori dal prodotto, campione al limite della soglia. O ripeti la
misura togliendolo, oppure lo scrivi nella riga «Portata» del verdetto e
apri la voce Q che lo chiude. Un revisore concorde non basta: un verdetto
con un limite di portata, per un traguardo o per la misura di una
condizione di successo, vale `parziale` finché la voce non è chiusa o
l'utente non accetta il rischio.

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
   la specifica è migliorata), traguardi se sono cambiati; se l'iterazione è
   una revisione di coerenza, azzera il contatore delle change archiviate;
   il registro dei semi di `progetto.md`, se la prova ne ha usato uno.
2. `diario.md`: una voce in coda (modello in `modelli/diario.md`), con la
   riga «Deleghe» se hai delegato.
3. Passi di chiusura aggiuntivi di `progetto.md`.
4. `git status --short`: devono esserci tutti i file attesi, specifica
   compresa se il diario dice di averla cambiata. Lancia lo script di
   controllo di `progetto.md`: se dà errori o uno script di modifica è fallito, correggi
   prima di committare.
5. Un **unico commit** sul ramo di lavoro con tutta l'iterazione:
   `affinamento P-NNN: <questione> → <verdetto>` e un corpo breve con le
   modifiche alla specifica. Nessuna riga di attribuzione. Nessun push.
6. Rispondi con 3–5 righe: questione, verdetto, cosa cambia nella specifica,
   prossima voce.

## Revisione di coerenza e revisione d'impegno

Alla cadenza del passo 1, al posto di una questione:

1. **Coerenza**: rileggi l'intera specifica, togli i componenti che le evidenze
   hanno reso superflui, riconcilia le contraddizioni, riallinea decisioni e
   questioni aperte, con lo script di controllo. Semplificare vale quanto
   aggiungere. Dopo LCA la specifica resta architettura: ciò che le
   specifiche di comportamento archiviate (`openspec/specs/`) già definiscono
   esce dalla specifica, a meno che non sia una decisione o un vincolo tra
   change; resta il rimando alla spec.
2. **Piano delle change** (dopo LCA): ricontrolla che il piano sia coerente
   («Dopo LCA: implementazione»);
   correggi dipendenze e assegnazioni delle voci Q e annota nel diario cosa è
   cambiato.
3. **Rischio**: rivedi `P`, `I` e le priorità delle voci aperte. Sposta voci
   chiuse e domande decise in `stato-archivio.md`.
4. **Traguardi**: rivaluta LCO e i criteri LCA; ogni criterio non soddisfatto
   ha una voce o una domanda U.
5. **Revisione d'impegno**: scrivi `revisioni/R<NN>.md` (modello in
   `modelli/revisione.md`), una pagina per l'utente, con le misure (righe e
   byte della specifica e di `stato.md` rispetto alla revisione precedente;
   verifiche indipendenti: quante concordi, quante con difetti di conteggio,
   quante con limiti di portata; revisioni del criterio: quante l'hanno
   corretto prima dell'esecuzione; deleghe per compito e livello: quante
   usate, corrette, rifatte). In
   `stato.md` la riga
   «Ultima revisione d'impegno confermata» la aggiorna l'utente, o tu quando
   conferma in questa sessione.

Al più una revisione d'impegno resta in attesa. Se arriva il momento di
scriverne una nuova e la precedente non è confermata: se quella ha domande U
aperte, è la «proposta LCA» o propone un cambio di rotta, **non scriverla**,
ferma il ciclo e chiedi la conferma; altrimenti la nuova la **sostituisce** e
ne riporta i cambiamenti, una volta sola (se anche la sostituta è in attesa,
ferma il ciclo). Il silenzio non conferma nulla: le scelte restano
provvisorie. Una revisione in attesa non ferma le iterazioni normali.

Una revisione d'impegno parla dello stato in cui è stata scritta. Se
l'utente la conferma dopo che nel frattempo sono state archiviate change o
sono nate decisioni o domande, prima aggiungi in testa alla pagina
«Aggiornata al <data>» con l'elenco di ciò che è cambiato: la conferma vale
sulla pagina aggiornata.

## Deleghe e livelli di modello

Il giudizio resta al modello della sessione; il lavoro lungo e ben delimitato
può andare a un sottoagente con un modello più economico. `progetto.md`,
sezione «Modelli per compito», dice quale modello corrisponde a ogni livello
(`economico`, `intermedio`, `principale`) e quale livello usa ogni compito;
il modello si passa nel parametro `model` dello strumento Agent. Se la
sezione manca, ogni sottoagente usa il modello della sessione.

- **Si possono delegare a un livello inferiore**: la lettura del riferimento
  (passo 3), la ricerca su internet (passo 4), la scrittura e l'esecuzione
  del prototipo (passo 5), solo dopo che il criterio è scritto in `ESITO.md`.
- **Restano a te**: la scelta della questione, `P` e `I`, il criterio, il
  verdetto, l'aggiornamento della specifica, le revisioni di coerenza e
  d'impegno. La revisione del criterio e la verifica indipendente usano un
  modello non inferiore a quello della sessione: un revisore più debole
  concorda più facilmente.
- **Delega solo il lavoro lungo.** Un sottoagente riparte senza contesto: una
  voce C, una ricerca su poche fonti, un prototipo di un solo script li fai
  tu. Ciò che può fare lo script di controllo non lo fa un modello.
- **Consegna.** Il sottoagente non ha letto questa skill: nella richiesta
  metti la domanda, i percorsi, i limiti che valgono per quel passo
  (riferimento in sola lettura, riservatezza, tetto di spesa, nulla lasciato
  in esecuzione) e che cosa deve restituire: per l'inventario `file:riga`,
  per la ricerca URL e data di ogni fonte, per il prototipo il comando unico
  e l'output reale, non riassunto. Per il prototipo riceve `ESITO.md` fino al
  criterio, che non modifica, e non assegna il verdetto.
- **Controllo a campione** prima di usare il risultato: apri due o tre
  `file:riga`, la fonte della versione o della licenza che decide la scelta,
  e riesegui il comando unico del prototipo (se la prova spende, leggi
  l'output grezzo e i log invece di ripeterla).
- **Registro.** Nel diario la riga «Deleghe» dice per ogni delega compito,
  livello ed esito: `usata` (il risultato ha retto al controllo), `corretta`
  (ne hai corretto una parte), `rifatta` (scartato e rifatto da te o da un
  livello superiore). La revisione d'impegno le conta per compito. Se dalla
  revisione precedente un compito ha due deleghe `corretta` o `rifatta`, da
  lì in poi usa per quel compito il livello superiore e proponi nella
  revisione la modifica di `progetto.md`.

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
- è il momento di una revisione d'impegno e la precedente non si può
  sostituire;
- 3 iterazioni consecutive non hanno migliorato la specifica;
- un problema richiede l'utente per proseguire su tutto (riferimento non
  configurato, ramo in conflitto, disco pieno).

All'arresto aggiorna la nota di passaggio (`HANDOFF.md`: cosa non è mergiato,
comandi per riprendere; per traguardi, backlog e domande rimanda a `stato.md`
senza ricopiarli) e presenta all'utente le **domande in attesa**, ognuna con la tua
raccomandazione, e l'eventuale revisione d'impegno da confermare.
