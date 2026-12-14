---
name: spirale
description: Esegue UNA iterazione autonoma di affinamento della specifica del progetto - sceglie la questione aperta a rischio più alto, studia il software di riferimento, cerca su internet le tecnologie attuali, costruisce un piccolo prototipo mirato, misura e aggiorna la specifica con le evidenze, fino al traguardo che la rende pronta per l'implementazione. Pensata per girare in ciclo senza intervento umano. Usare quando l'utente chiede di affinare, verificare o far evolvere la specifica tramite prototipi o ricerca.
argument-hint: "[questione o tema su cui concentrarsi, facoltativo]"
---

# Spirale: progettare per evidenze

Metodo versione 1.12, 2026-12-14.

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
| `stato-archivio.md` | voci chiuse e domande decise tolte da `stato.md`; si consulta per ID, mai per intero |
| `diario.md` | una voce per iterazione o evento, solo in coda, mai riscritta; tiene le ultime voci |
| `diario/AAAA-MM.md` | le voci più vecchie del diario, spostate lì senza modifiche; si consultano per ID, mai per intero |
| `parita.md` | inventario funzionale del riferimento e copertura nella specifica; dopo LCA anche nel prodotto |
| `revisioni/R<NN>.md` | revisioni d'impegno per l'utente |
| `prototipi/NNN-slug/` | codice del prototipo ed `ESITO.md` |
| `openspec/` | dopo LCA: change e specifiche di comportamento del prodotto; la skill le legge, non le scrive |

Quattro parti della procedura stanno in file accanto a questo e si leggono solo
quando servono; le loro regole valgono quanto queste:

| File | Quando leggerlo |
|---|---|
| `dopo-lca.md` | LCA confermato: a ogni iterazione e a ogni evento |
| `revisioni.md` | l'iterazione è una revisione di coerenza; l'utente conferma una revisione d'impegno |
| `deleghe.md` | prima di lanciare un sottoagente |
| `due-modi.md` | `progetto.md` dichiara i modi di lavoro; prima di aprire un ciclo di miglioramento |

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

**Dopo LCA.** L'implementazione procede per change con OpenSpec
(`openspec/`), fuori da questa skill, fin dove lo consente `progetto.md`. Le
regole di quel tratto (ingresso delle voci nuove, incrementi, piano delle
change, IOC, change della prova, cancelli delle voci, contatore delle change
archiviate) sono in `dopo-lca.md`: quando LCA è confermato, leggilo a ogni
iterazione e a ogni evento.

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

1. Leggi `progetto.md`; se LCA è confermato, anche `dopo-lca.md`.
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
5. Leggi ciò che serve all'iterazione, non i file (vedi «Letture per ID»).

**Letture per ID.** Ogni file letto per intero si paga di nuovo a ogni
iterazione e in ogni sottoagente. Lo script di controllo con `--contesto`
stampa l'avvio: contatori, traguardi, voci aperte per priorità, domande non
decise, change non archiviate, ultime voci del diario, ciascuna con
`file:riga`. Scelta la voce, `--contesto <ID …>` (Q, D, U, CS, P-NNN) dà la
sua riga e ogni riga di stato, archivio, specifica e diario che la cita. Da
lì leggi quelle righe, le ultime 3 voci del diario e le sezioni della
specifica a cui rimandano (`grep -n '^#'` per i titoli, poi l'intervallo di
righe). Mai per intero: `stato-archivio.md`, i file per mese del diario e le
change archiviate (solo per ID o per nome); la specifica (solo alla
revisione di coerenza, dove la lettura può andare a un revisore);
`stato.md`, se l'iterazione non ne riscrive la struttura (una revisione di
coerenza, il piano delle change). I file di questa skill da leggere «quando
servono» si leggono quando servono, non a ogni avvio.

### 1. Scelta della questione

Se l'iterazione è la quinta dall'ultima revisione, o se dopo LCA il
contatore «Change archiviate dall'ultima revisione di coerenza» è arrivato
a tre, o se l'argomento la chiede (`/spirale revisione di coerenza`), fai
una **revisione di coerenza** (leggi `revisioni.md`) invece di una questione.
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

**Banco fedele al prodotto.** Il banco fa scattare le garanzie del prodotto
che la misura tocca (controlli, contratti, permessi, approvazioni) con gli
stessi strumenti che usa una persona vera: un banco che le aggira misura un
prodotto che non esiste. `progetto.md` elenca le garanzie che il banco
attiva e quelle che non attiva; una garanzia non attivata che la misura
tocca è un limite di portata del verdetto.
Fedele vuol dire anche sul percorso del prodotto e alla sua scala. Quando il
codice che la voce tocca esiste, il prototipo lo esegue nel percorso del
prodotto (i suoi strumenti, la sua sandbox, i suoi strati di uscita), non in
un involucro accanto: una misura fuori dal percorso è un limite di portata.
`progetto.md` dichiara la scala che il prodotto deve reggere al primo uso
vero (tabelle, righe, file, persone); un banco più piccolo di un ordine di
grandezza è un limite di portata del verdetto, e la prima prova a quella
scala è una voce del backlog, prima del traguardo che ne dipende.

**Revisione del criterio.** Il revisore del passo 6 arriva a prova fatta,
quando un difetto del criterio costa una ripetizione. Quando la prova conta
per un traguardo (LCA 4, IOC, la misura di una condizione di successo) o la
voce è di priorità A o ha `I = 3`, prima di eseguire lancia un sottoagente
nuovo con `ESITO.md` fino al criterio e chiedigli che cosa lo farebbe
passare a torto (con un modello non inferiore al tuo, vedi `deleghe.md`): un controllo che non può fallire, casi di verifica già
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
- per una base di codice estesa delega la lettura a un sottoagente di
  ricerca in sola lettura con domande precise («come calcola X, quali
  tabelle tocca, quali casi limite gestisce») e annota `file:riga` nelle conclusioni; il livello di modello
  è in `deleghe.md`;
- descrivi il **comportamento** (cosa fa, con quali regole), non
  l'implementazione: si replica la funzione, non il codice.

### 4. Ricerca su internet (se pertinente)

Gli strumenti web sono quelli dell'harness (`progetto.md`, «Harness»):
caricali se li carica a richiesta. Per ricerche ampie delega a un
sottoagente generico chiedendo una tabella di confronto con fonti, così nel
tuo contesto resta solo la conclusione (livello di modello in `deleghe.md`).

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
  per ogni seme l'uso e la prova, e lo aggiorni alla chiusura. Un numero è
  consumato per ogni generatore del progetto: un seme di verifica è nuovo
  in tutto il registro, e lo prenoti lì prima della prova. Anche i
  casi di verifica si consumano: `progetto.md` tiene per ogni banco una
  scorta di casi mai usati, e quando non basta più per una prova scriverne
  di nuovi è una voce del backlog, prima della prossima prova che conta.
- **Servizi esterni** in container definiti nella cartella del prototipo. A
  fine iterazione non resta nulla in esecuzione.
- **Tempo limitato**: al massimo 3 approcci diversi. Se nessuno funziona il
  verdetto è `non concluso` con il motivo: è un risultato valido.
- File di dati e output pesanti in `.gitignore`: l'esito tiene il comando che
  li rigenera, la loro impronta e l'estratto che decide ogni punto; un output
  che costa rigenerare si tiene compresso. Lo script di controllo avvisa sui
  file versionati oltre 500 KB. Nessuna operazione distruttiva fuori da
  `prototipi/` e dalla scratchpad.
- **LLM nella prova**: a pagamento solo se l'utente l'ha autorizzato in questa
  sessione (modelli e tetti in `progetto.md`). Il tetto lo impone il codice,
  non il prompt; la chiave passa al solo processo, mai stampata, salvata o
  scritta nei log, e dopo la prova si verifica che non compaia in nessun file.
  Verso qualunque modello solo dati sintetici. Registra ogni input degli
  strumenti (SQL compreso): senza, un errore del modello non si può spiegare.
  Il costo effettivo va nell'esito.
- **Misure non deterministiche** (un agente LLM, un sistema sotto carico):
  una sola esecuzione per variante non basta. Prima di correggere misura la
  variabilità a codice fermo (almeno due esecuzioni) e scrivi la forbice
  nell'esito. Strumenta prima di correggere: un fallimento che la traccia
  non spiega non si corregge. Una correzione è attribuibile solo se la
  traccia mostra che è scattata nelle esecuzioni migliorate; un
  miglioramento dentro la forbice non è un miglioramento.
- **Delega**: a criterio scritto, scrittura ed esecuzione di un prototipo
  lungo possono andare a un sottoagente di livello inferiore (`deleghe.md`). Restituisce comando unico e output reale; il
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

1. `stato.md`: stato della voce (`chiusa`, `bloccata`, `non conclusa`, o
   `rinviata` con il motivo), nuove voci, contatore delle iterazioni e di
   quelle senza progressi (azzeralo se la specifica è migliorata), traguardi
   se sono cambiati; se l'iterazione è una revisione di coerenza, azzera il
   contatore delle change archiviate; il registro dei semi di `progetto.md`,
   se la prova ne ha usato uno.
2. `diario.md`: una voce in coda (modello in `modelli/diario.md`), con la
   riga «Deleghe» se hai delegato. Entro 1500 caratteri: verdetto, che cosa
   è cambiato e i rimandi; il dettaglio sta in `ESITO.md` o nel design
   archiviato, e ogni riga la paga l'iterazione successiva.
3. Passi di chiusura aggiuntivi di `progetto.md`.
4. `git status --short`: devono esserci tutti i file attesi, specifica
   compresa se il diario dice di averla cambiata. Lancia lo script di
   controllo di `progetto.md`: se dà errori o uno script di modifica è fallito, correggi
   prima di committare.
5. Un **unico commit** sul ramo di lavoro con tutta l'iterazione:
   `affinamento P-NNN: <questione> → <verdetto>` e un corpo breve con le
   modifiche alla specifica. L'oggetto sta in una riga di un centinaio di
   caratteri, perché il log di git si rilegge a ogni avvio: misure e
   dettagli vanno nel corpo. Nessuna riga di attribuzione. Nessun push.
6. Rispondi con 3–5 righe: questione, verdetto, cosa cambia nella specifica,
   prossima voce.

## Deleghe

Il lavoro lungo e ben delimitato (lettura del riferimento, ricerca, prototipo
a criterio scritto) può andare a un sottoagente con un modello più economico;
il giudizio resta a te, e i revisori non usano mai un modello inferiore al
tuo. Prima di lanciare un sottoagente leggi `deleghe.md`: livelli, consegna
breve, sorveglianza, controllo a campione, registro nel diario.

## Più sessioni

Un'altra sessione può fare da regia con l'utente: manda messaggi a questa,
oppure la lancia come suo sottoagente.

- Integra ogni messaggio all'inizio dell'iterazione successiva, nel suo commit:
  nuove voci di backlog con `P` e `I` stimati da te.
- Una **decisione dell'utente** presa nella sessione di regia la scrive la
  regia stessa (evento nel diario, domanda U decisa, in un suo commit) e vale
  come decisa. Una che ti arriva solo come messaggio è «riferita»: la scelta
  resta provvisoria finché la regia non la registra o l'utente non la
  conferma in questa sessione.
- **Spese e credenziali** non si autorizzano per messaggio: la voce resta
  `bloccata` finché l'utente non conferma qui.
- Non toccare i file non tracciati o modificati che non sono tuoi.

## Arresto del ciclo

Fermati (come, per il tuo harness: `progetto.md`, «Harness») quando:

- i criteri LCA 1–4 sono soddisfatti: scrivi la revisione d'impegno «proposta
  LCA» e proponi il passaggio all'implementazione;
- nessuna voce del backlog è `aperta` o `in corso`, e non resta nessuna
  change da costruire;
- è il momento di una revisione d'impegno e la precedente non si può
  sostituire;
- 3 iterazioni consecutive non hanno migliorato la specifica;
- un problema richiede l'utente per proseguire su tutto (riferimento non
  configurato, ramo in conflitto, disco pieno).

I primi quattro li mostrano i file: `controlla.py --contesto` chiude con una
riga `STOP: <motivi>` ed esce con 3 quando ne vale uno (per una revisione
d'impegno, quando quella in attesa è la «proposta LCA» o una sostituta).
Rilancialo dopo il commit che chiude l'iterazione. Gli altri li giudichi tu.

All'arresto aggiorna la nota di passaggio (`HANDOFF.md`: cosa non è mergiato,
comandi per riprendere; per traguardi, backlog e domande rimanda a `stato.md`
senza ricopiarli) e presenta all'utente le **domande in attesa**, ognuna con la tua
raccomandazione, e l'eventuale revisione d'impegno da confermare.
