# Spirale: dopo LCA

Parte della procedura di `SKILL.md`. Si legge a ogni iterazione e a ogni
evento quando LCA è confermato (in testa a `stato.md`): dice come entrano le
voci nuove, come si tiene il piano delle change e quando l'implementazione è
finita (IOC). L'implementazione procede per change con OpenSpec
(`openspec/`), fuori da questa skill, fin dove lo consente `progetto.md`; i
due lati si toccano in `stato.md`.

## Voci nuove

- Ogni voce nuova dichiara nel testo quali principi, D o prove tocca
  («Tocca: …»). Se non ne contraddice nessuna va in «Dopo LCA».
- Se ne contraddice una (per una decisione dell'utente vedi «Eventi fuori
  iterazione» in `SKILL.md`), non va in «Dopo LCA»: o diventa di priorità A
  e riapre LCA, oppure entra in un **incremento**.
- Ogni voce A o B di «Dopo LCA» dice nel testo prima di quale change va
  chiusa («Prima della change N»): se quella change viene archiviata con la
  voce ancora aperta, lo script di controllo dà errore.
- Una change che incontra un'incertezza tecnica apre una voce in «Dopo LCA»
  che nomina la change e chiede un'iterazione (`/spirale <voce>`): passi di
  sempre, e il design della change cita l'`ESITO.md`. Anche quando la misura
  si fa sul codice della change, l'iterazione ha la sua voce nel diario e
  il suo commit, prima del commit che archivia la change.

## Incrementi

Un incremento ha i suoi traguardi (LCO e LCA con gli stessi criteri,
limitati alle voci dell'incremento), registrati in testa a `stato.md`.

- Quando si apre, ogni criterio del suo LCO e del suo LCA ha subito la voce
  o la domanda U che lo chiude, prova dall'inizio alla fine compresa (fatta
  su un prototipo prima che esistano le change dell'incremento, ha un limite
  di portata).
- Nessun traguardo è «sì» senza i suoi criteri: un incremento senza
  incertezze tecniche lo dichiara («nessuna voce A o B») e l'utente lo
  conferma.
- Si affina dopo l'implementazione del traguardo precedente; il traguardo
  raggiunto resta valido per ciò che copre.
- Le sue change entrano nel piano al suo LCA; fino ad allora le sue
  condizioni di successo le portano le sue voci.
- Si chiude con il suo IOC: gli stessi criteri, limitati alle sue change e
  alle sue condizioni di successo, con la prova ripetuta sul prodotto.

## Piano delle change

Sezione «Implementazione» di `stato.md`: l'elenco ordinato delle change che
realizzano l'architettura, ognuna con le D e le Q che copre.

- Ogni decisione D sta in almeno una change oppure è rinviata con il
  motivo.
- Ogni condizione di successo sta nella change che la misura sul prodotto
  (la riga del piano cita la sua sigla, o la misura della condizione nomina
  la change o una sua voce Q), oppure è un rischio accettato.
- Il piano è **coerente** quando ogni change usa solo ciò che costruiscono
  lei e le change da cui dipende, e ogni voce Q aperta sta nella change che
  scrive il codice che tocca. Si controlla quando si scrive il piano, a
  ogni revisione di coerenza e prima di proporre ogni change (regola della
  proposta in `modelli/openspec-config.yaml`).
- La parte meccanica la fa lo script di controllo indicato in
  `progetto.md`: D e condizioni di successo coperte, voci Q citate esistenti, dipendenze verso change
  precedenti e senza cicli, nessuna change archiviata che dipende da una da
  fare. Avvisa quando una change non ancora archiviata raccoglie più di
  cinque voci Q aperte: si divide.
- **Prima le funzioni**: il piano mette prima le change che aggiungono
  funzioni; le rifiniture aspettano il loro blocco alla fine
  dell'incremento («Rifiniture alla fine»).
- **Il ritmo lo tiene il contatore** «Change archiviate dall'ultima
  revisione di coerenza», in testa a `stato.md`: l'evento di archiviazione
  lo aumenta di uno, la revisione di coerenza lo azzera. Alla quinta change
  lo script di controllo avvisa: la prossima azione è la revisione, prima
  di proporre altre change; dalla sesta dà errore. Prima di LCA la revisione
  resta ogni cinque iterazioni.

## Rifiniture alla fine

Un difetto o un residuo è **strutturale** quando viola una garanzia, dà un
numero sbagliato, tocca dati o sicurezza, oppure blocca una change
successiva o la prova di un traguardo: si corregge subito, nella prossima
change che tocca quel codice o in una change di consolidamento.

Ogni altro è una **rifinitura**: testo e forma delle uscite, esperienza
d'uso, residui di conteggio di un banco che non cambiano un verdetto,
pulizie.

- Non apre subito una change di consolidamento: va in un elenco, quello
  dei difetti del modo leggero per l'esperienza (`due-modi.md`), la sezione
  «Rifiniture» di `stato.md` per il resto, una riga ciascuna con dove è
  stata trovata.
- L'elenco si fa in un blocco unico alla fine dell'incremento, prima della
  prova o della revisione d'impegno del suo traguardo: nella change di
  consolidamento che precede la prova, in modo leggero per l'esperienza.
- Una rifinitura che si scopre bloccare qualcosa è strutturale: passa nel
  piano o in «Dopo LCA».

**Correggere senza simulare.** Un difetto chiaro e circoscritto, strutturale
o rifinitura, la cui correzione si capisce leggendo il codice, si corregge
subito con uno o due test mirati: nessuna prova col modello, misura sul
banco, campagna di mutanti o giro di revisione in più per confermarlo. Prove
col modello e misure servono ai traguardi e agli effetti che il codice da
solo non mostra. Un difetto di un numero o di una garanzia tiene il suo test
rosso prima e la verifica indipendente dove è obbligatoria, in un giro.

**Giri lunghi su casi reali.** Un banco di casi reali in cui una sessione
dell'agente dura quasi un'ora è il ciclo più lento del progetto: si punta
all'obiettivo con meno giri possibile.

- Si legge la traccia dell'ultimo giro per trovare ogni punto in cui il filo
  si perde, si correggono tutti con test mirati, poi un giro: non un giro per
  correzione.
- Prima di spendere un giro si prova la correzione in modo deterministico sui
  dati veri quando si può (un lettore nuovo sui file veri contro i totali che
  la persona conosce): secondi, nessun modello.
- Prima di un giro che dipende da sorgenti remote, una sonda di connessione a
  ciascuna (un handshake, secondi). Un giro in cui una sorgente è caduta a
  metà si scarta, non si legge come difetto dell'agente.
- Un giro è un passo a sé, dopo il commit, e l'utente può fermarlo: alla fine
  o all'interruzione non resta acceso nulla (istanza, tunnel).

## IOC

L'implementazione è finita quando valgono tutte:

1. ogni change del piano è archiviata o rinviata dall'utente;
2. nessuna voce di priorità A aperta, o un rischio accettato;
3. la prova dall'inizio alla fine è ripetuta sul prodotto con lo stesso
   banco e la stessa soglia;
4. ogni condizione di successo è misurata sul prodotto, o è un rischio
   accettato;
5. se il profilo dichiara un'interfaccia utente, una **prova d'uso**: una persona dello
   stakeholder d'uso svolge i compiti principali sul prodotto e lo dice
   usabile;
6. l'utente conferma.

La prova d'uso non aspetta IOC: appena una pagina si può usare la persona la
prova, e i difetti trovati seguono il modo leggero (`due-modi.md`).

## Regole per una change

**Il criterio viene prima del codice.** Una change che tocca una garanzia,
un numero o un dato (le aree pesanti di `progetto.md`, se dichiara i modi)
scrive nel design, prima del codice, il suo criterio di accettazione in
punti numerati. Un sottoagente nuovo lo rivede prima del codice, come al
passo 2 di `SKILL.md` (che cosa lo farebbe passare a torto), solo per la
prova di un traguardo, una voce di priorità A o `I` = 3. Negli altri casi
bastano i test rossi prima e i mutanti sulle garanzie: ogni punto su una
garanzia ha un test che fallisce quando il suo controllo si toglie o si
inverte.

- Il criterio copre solo ciò che la change può rompere: punti misurabili
  sulle garanzie che tocca, non una seconda specifica della change (il
  comportamento sta nelle sue specifiche). Come misura indicativa sta in
  circa 40 righe; oltre, il design dice perché.
- I test nuovi si eseguono prima sul codice com'era, dove devono fallire.
- All'archiviazione il design riporta l'esito punto per punto e le
  correzioni fatte al criterio strada facendo, con il motivo; l'evento nel
  diario vi rimanda e non lo ricopia.
- Le esecuzioni che decidono un punto e condividono una risorsa (una porta,
  un container, una GPU) vanno una dopo l'altra: un fallimento nato da
  esecuzioni sovrapposte si ripete da solo prima di contare come fallimento
  o di arrivare all'utente come deroga.

**Change piccole, attese brevi.**

- Una change prende una voce, o una sua parte: la parte in modo pesante
  separata da quella leggera, e una misura con un modello come passo a sé,
  dopo il commit del codice che misura.
- Test proporzionati: test mirati e del pacchetto toccato, durante il
  lavoro e alla chiusura; anche quelli dei pacchetti che lo usano se la
  change tocca codice comune (un protocollo, una porta, una configurazione);
  la suite intera solo prima di un push. Dentro un sottoagente solo test
  mirati e veloci: niente container, immagini da ricostruire o istanze. Ogni
  test e ogni comando ha un tempo massimo, così quello che resta appeso
  fallisce da solo invece di tenere ferma la sessione.
- Una verifica indipendente solo dove è obbligatoria (passo 6 di
  `SKILL.md`): `I` = 3, una garanzia toccata, un verdetto che rivede una D
  o tocca un principio, `smentita`, una voce A o uno spostamento nel piano.
  Regola d'uscita: al più due giri, il secondo solo su un difetto bloccante
  e limitato a quello.
- Una change non aspetta ore un'esecuzione: è troppo grande, ha un test
  senza limite, o contiene una misura lunga che va nella coda (sotto). Si
  divide, o si corregge prima il test.
- Se `progetto.md` nomina una prova a secco del prodotto dall'inizio alla
  fine (senza modelli a pagamento), una change che ne tocca il percorso la
  supera prima di essere archiviata: le parti funzionano insieme solo dove
  si eseguono insieme. Questa prova d'insieme, o quella sull'istanza usa e
  getta, la lancia l'orchestratore una volta, alla fine della change o del
  gruppo di change in parallelo: non a ogni parte, né per confermare una
  correzione che si legge nel codice.
- Una change che cambia chi esegue un percorso o con quali permessi (una
  sessione che passa da una persona a un agente) aggiorna nello stesso
  commit il codice della prova che lo esercita: altrimenti la prova
  successiva fallisce per il banco, non per il prodotto.
- Le uscite grezze delle verifiche di una change seguono la regola dei
  prototipi (`.gitignore`, e nel design l'estratto che decide ogni punto);
  il commit che l'archivia ha un oggetto di una riga, come quello di
  un'iterazione.

**Implementare con i sottoagenti.** La sessione che guida la change tiene
le specifiche, il design e il giudizio; il codice di una change lunga lo
scrivono sottoagenti nuovi (`deleghe.md`); una change piccola (pochi file,
modifica evidente) la fai tu, senza sottoagenti.

- Dividi i task della change in gruppi che finiscano entro il limite di
  passi, ognuno con i file che tocca. I gruppi su file disgiunti vanno in parallelo;
  quelli che condividono un file vanno uno dopo l'altro, o allo stesso
  sottoagente.
- La consegna dà i task del gruppo, i percorsi di design e specifiche con i
  punti che valgono per lui, i file che può toccare, il comando dei test con
  il suo tempo massimo. Il sottoagente scrive prima i test e ne restituisce
  l'output, rosso e poi verde; non fa commit, non spunta i task e non tocca
  `stato.md` né il diario.
- Tu riesegui i test, leggi il diff, spunti i task. Il livello sta in
  `progetto.md`, «Modelli per compito».
- L'ordine alla fine: test mirati e mutanti, poi la verifica indipendente
  dove è obbligatoria, poi le sue correzioni, poi la suite intera se è
  dovuta, e per ultime le misure. Una verifica che trova un difetto dopo una
  misura lunga fa buttare la misura.

**Misure lunghe.** Una misura di un'ora o più (la memoria nel tempo, la
durata, una notte di carico) resta fuori dalla change.

- La change porta lo script della misura, provato per pochi minuti, e una
  riga nella sezione «Misure lunghe» di `stato.md`: comando, durata, la voce
  Q che chiude, entro quando. Il punto che decide è un limite di portata nel
  design («misurato dopo: Q<n>»), e la change si archivia.
- La coda si esegue quando la macchina è libera (di notte, tra due change),
  una misura alla volta, su un commit annotato. L'esito è un evento nel
  diario; se fallisce, apre una voce Q.
- La prova di un traguardo non parte con una misura da cui dipende ancora in
  coda, a meno che l'utente accetti il rischio.

**Change in parallelo.** Fino a tre change vanno insieme quando toccano
pacchetti o file disgiunti, e non la stessa istanza.

- Ognuna lavora in un git worktree proprio, su un ramo da `main`. Il
  worktree può partire da una base vecchia: il sottoagente fa `git rebase
  main` come primo passo, prima di leggere `stato.md` o il codice.
- L'orchestratore, la sessione che le ha lanciate, le integra su `main`
  una alla volta: rebase su `main`, test mirati e del pacchetto, merge
  fast-forward, poi rimozione del worktree e del ramo. Un conflitto o un
  test rosso rimanda la change al suo worktree.
- Due change integrate senza errori possono rompere insieme un inventario
  condiviso (un elenco chiuso controllato da un test: comandi, strumenti,
  file) che nessuna delle due vede da sola: dopo l'integrazione della
  seconda si rilanciano i test d'inventario.
- Contatori, `stato.md` e diario li aggiorna solo l'orchestratore, in
  serie, dopo ogni merge; una change in un worktree non li tocca.
- Una change che si scopre toccare i file di un'altra si ferma finché
  quella non è integrata.
- A fine lavoro non restano worktree né rami di change integrate o
  abbandonate (`git worktree list`, `git branch`).

**La change della prova.** La change che porta la prova di un traguardo
(IOC, o il LCA di un incremento) contiene solo la prova: banco, criterio,
misure.

- Le correzioni al prodotto, i residui delle change precedenti e
  l'elenco delle rifiniture stanno in una change di consolidamento che la
  precede.
- Il criterio si scrive a prodotto congelato, e l'`ESITO.md` annota il
  commit.
- Finché la prova non è eseguita l'`ESITO.md` dichiara in testa «Stato: in
  corso» e il suo seme sta nel registro come «verifica (in corso)»: lo
  script di controllo avvisa e rinvia esiti, verdetto e verifica alla
  chiusura, quando la riga si toglie e il seme diventa «verifica».
- Se la prova fallisce, la correzione è un'altra change e la prova si
  ripete con dati di verifica nuovi.

## Git e strumenti

- Il formattatore solo sui file del suo perimetro: lanciato su un file
  escluso dalla sua configurazione o su una cartella con stile proprio, lo
  riformatta tutto e il diff nasconde la modifica.
- Dopo un commit importante, `sync`: un riavvio improvviso può lasciare
  oggetti vuoti nel repository. Per ripararlo: copia di `.git`, oggetti
  vuoti spostati fuori, ref all'ultimo commit sano, indice rifatto, `git
  fsck` pulito.
- Prima di un push, solo se l'utente lo chiede, i commit si uniscono per
  filone (una change, una prova, una revisione). Lo squash perde l'ordine
  che dimostrava che seme e criterio erano fissati prima della misura: il
  messaggio del commit unito elenca i commit originali con le date, o un
  tag locale, mai pushato, li conserva.
