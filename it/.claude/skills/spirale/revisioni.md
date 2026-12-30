# Spirale: revisione di coerenza e revisione d'impegno

Parte della procedura di `SKILL.md`. Si legge quando l'iterazione è una
revisione di coerenza e quando l'utente conferma una revisione d'impegno.

Alla cadenza del passo 1 di `SKILL.md`, al posto di una questione:

1. **Coerenza**: rileggi l'intera specifica, togli i componenti che le evidenze
   hanno reso superflui, riconcilia le contraddizioni, riallinea decisioni e
   questioni aperte, con lo script di controllo. Semplificare vale quanto
   aggiungere. Dopo LCA la specifica resta architettura: ciò che le
   specifiche di comportamento archiviate (`openspec/specs/`) già definiscono
   esce dalla specifica, a meno che non sia una decisione o un vincolo tra
   change; resta il rimando alla spec. I file che una sessione nuova legge
   per primi (le istruzioni del progetto, la nota di passaggio) devono dire
   lo stesso stato: riallineali, o elenca nella revisione d'impegno ciò che
   non spetta a te modificare. La lettura si può delegare a un revisore
   (`deleghe.md`); uno in sola lettura consegna le correzioni come patch,
   che applichi tu e verifichi con lo script di controllo.
2. **Piano delle change** (dopo LCA): ricontrolla che il piano sia coerente
   (`dopo-lca.md`);
   correggi dipendenze e assegnazioni delle voci Q e annota nel diario cosa è
   cambiato.
3. **Rischio**: rivedi `Prob.`, `Imp.` e le priorità delle voci aperte.
   Sposta voci chiuse e domande decise in `stato-archivio.md`; se lo script
   avvisa ancora (la sua soglia conta solo ciò che si può accorciare, non le
   righe delle voci aperte, delle domande aperte e delle change non ancora
   archiviate), accorcia ciò che è storia (righe delle change archiviate,
   traguardi raggiunti), non il testo di una voce aperta. Una voce C aperta
   senza cancello, citata la prima volta prima delle ultime tre revisioni
   d'impegno (`--contesto` dà la data), non resta com'è: chiudila con
   un'annotazione, rinviala con il motivo (stato `rinviata`, in archivio)
   o scrivi nella sua riga che cosa aspetta. Un backlog che nessuno
   prenderà si rilegge lo stesso a ogni avvio. Sposta le voci
   più vecchie del diario nei file per mese con
   `modelli/archivia-diario.py`, che lascia le ultime cinque in `diario.md`
   e non modifica nessuna voce, poi rilancia lo script di controllo: i
   contatori si leggono su tutti i file.
4. **Traguardi**: rivaluta LCO e i criteri LCA; ogni criterio non soddisfatto
   ha una voce o una domanda U.
5. **Revisione d'impegno**: scrivi `revisioni/R<NN>.md` (modello in
   `modelli/revisione.md`), una pagina per l'utente, con le decisioni a
   senso unico prese dalla precedente (`criteri.md`), da confermare, e con
   le misure (righe e
   byte della specifica e di `stato.md` rispetto alla revisione precedente,
   byte di `diario.md`;
   verifiche indipendenti: quante concordi, quante con difetti di conteggio,
   quante con limiti di portata; revisioni del criterio: quante l'hanno
   corretto prima dell'esecuzione; deleghe per compito e livello: quante
   usate, corrette, rifatte; difetti trovati dopo: voci aperte da una prova
   su ciò che una prova o una change precedente aveva dato per buono, con i
   giorni passati e se la causa è il banco; sessioni dalla revisione
   precedente, con `modelli/costo-sessioni.py --dal <data>` dove l'harness
   conserva le trascrizioni: richieste, token letti, quota e media dei
   sottoagenti, i loro passi e la quota delle deleghe oltre i 200 passi). In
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
