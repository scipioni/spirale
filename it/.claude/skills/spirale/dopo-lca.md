# Spirale: dopo LCA

Parte della procedura di `SKILL.md`. Si legge a ogni iterazione e a ogni evento
quando LCA è confermato (in testa a `stato.md`): dice come entrano le voci
nuove, come si tiene il piano delle change e quando l'implementazione è
finita (IOC).

**Ingresso dopo LCA.** Ogni voce nuova dichiara nel testo quali P, D o
prove tocca («Tocca: …»). Se non ne contraddice nessuna va in «Dopo LCA».
Se ne contraddice una (per una decisione dell'utente vedi «Eventi fuori
iterazione» in `SKILL.md`), non va in «Dopo LCA»: o diventa di priorità A e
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
  se il prodotto ha un'interfaccia, una **prova d'uso**: una persona dello
  stakeholder d'uso svolge i compiti principali sul prodotto e lo dice
  usabile; conferma dell'utente. La prova d'uso non aspetta IOC: appena una
  pagina si può usare la persona la prova, e i difetti trovati seguono il
  modo leggero (`due-modi.md`).
- Una change che incontra un'incertezza tecnica apre una voce in «Dopo LCA»
  che nomina la change e chiede un'iterazione (`/spirale <voce>`): passi di
  sempre, e il design della change cita l'`ESITO.md`. Anche quando la
  misura si fa sul codice della change, l'iterazione ha la sua voce nel
  diario e il suo commit, prima del commit che archivia la change.
- **La change della prova.** La change che porta la prova di un traguardo
  (IOC, o il LCA di un incremento) contiene solo la prova: banco, criterio,
  misure. Le correzioni al prodotto e i residui delle change precedenti
  stanno in una change di consolidamento che la precede. Il criterio si
  scrive a prodotto congelato, e l'`ESITO.md` annota il commit. Finché la
  prova non è eseguita l'`ESITO.md` dichiara in testa «Stato: in corso» e il
  suo seme sta nel registro come «verifica (in corso)»: lo script di
  controllo avvisa e rinvia esiti, verdetto e verifica alla chiusura, quando
  la riga si toglie e il seme diventa «verifica»; se la prova
  fallisce, la correzione è un'altra change e la prova si ripete con dati
  di verifica nuovi. Lo script di controllo avvisa quando una change non
  ancora archiviata raccoglie più di cinque voci Q aperte: si divide.
- **Il ritmo dopo LCA lo tiene il contatore** «Change archiviate
  dall'ultima revisione di coerenza» in testa a `stato.md`: l'evento di
  archiviazione lo aumenta di uno, la revisione di coerenza lo azzera.
  Alla terza change lo script di controllo avvisa: la prossima azione è la
  revisione, prima di proporre altre change; dalla quarta dà errore.
