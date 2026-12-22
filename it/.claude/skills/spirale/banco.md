# Spirale: banco, semi e LLM in una prova

Parte della procedura di `SKILL.md`. Si legge prima di scrivere il criterio
di una prova che misura su un banco o sul codice del prodotto, ha casi di
taratura e di verifica o un esaminatore, o non è deterministica; e, se il
profilo di `progetto.md` non dice no, di una prova che usa un seme o chiama
un LLM.

**Prova pilota del banco.** Prima di fissare il criterio, e prima della sua
revisione, un'esecuzione di pochi minuti su dati a perdere mostra che il
banco sa decidere. In un progetto 12 prove su 28 sono finite `non
concluso`, circa otto per colpa del banco, dei controlli o del carico della
macchina, non dell'ipotesi: nessuno aveva provato il banco, si era solo
letto il criterio.

- **Da un capo all'altro**: il comando unico va dai dati alla tabella dei
  punti, script di analisi compreso, sul caso più piccolo.
- **I controlli possono fallire**: la variante palesemente sbagliata (il
  controllo tolto, il modello vuoto, il valore atteso sbagliato) fallisce i
  punti che deve fallire, e quella giusta può superarli.
- **La macchina è abbastanza libera**: per una misura di tempo o di carico,
  due esecuzioni uguali danno la forbice; se è più larga del margine della
  soglia, il banco non decide. Prima di eseguire libera la macchina, allunga
  la misura o cambia ciò che misuri.
- **Vale come taratura**: i casi e i semi che legge sono consumati, e i suoi
  numeri non stanno nei risultati. Può correggere banco, punti e soglie,
  perché non c'è ancora una prova che conta; dopo quella il criterio non si
  tocca più.
- Una riga in `ESITO.md` («Prova pilota»): che cosa è girato, che cosa ha
  corretto. Se la prova pilota fallisce due volte per il banco, il banco è
  una questione a sé: una prova più piccola, o una voce Q.

**Casi ed esaminatore.** La separazione tra taratura e verifica vale per i
dati, per i **casi** e per l'**esaminatore**.

- Se la misura usa gli stessi compiti su cui hai tarato e cambia solo i
  dati, dichiaralo: il verdetto vale per dati nuovi, non per compiti nuovi.
- Ciò che giudica (golden, persona simulata, script di giudizio) resta lo
  stesso tra taratura e misura; se lo cambi, almeno una ripetizione della
  misura usa l'originale.

**Banco fedele al prodotto.** Un banco che aggira le garanzie, il
percorso o la scala del prodotto misura un prodotto che non esiste. Ognuna
di queste tre condizioni, quando non è rispettata, è un limite di portata
del verdetto (`SKILL.md`, passo 6):

- **Garanzie.** Il banco fa scattare le garanzie del prodotto che la misura
  tocca (controlli, contratti, permessi, approvazioni) con gli stessi
  strumenti che usa una persona vera. `progetto.md` elenca le garanzie che
  il banco attiva e quelle che non attiva.
- **Percorso.** Quando il codice che la voce tocca esiste, il prototipo lo
  esegue nel percorso del prodotto (i suoi strumenti, la sua sandbox, i suoi
  strati di uscita), non in un involucro accanto.
- **Scala.** `progetto.md` dichiara la scala che il prodotto deve reggere al
  primo uso vero (tabelle, righe, file, persone). Un banco più piccolo di un
  ordine di grandezza è un limite di portata, e la prima prova a quella
  scala è una voce del backlog, prima del traguardo che ne dipende.

**Un solo file di banco.** I dati di riferimento usati da più prototipi
stanno in un solo file versionato (CSV o JSON), con una colonna taratura o
verifica. Prototipi e test del prodotto lo leggono, non lo ricopiano.

**Semi e casi si consumano.**

- Se il banco è generato da un seme, i semi di taratura e di verifica sono
  quelli dichiarati in `progetto.md`; un seme di verifica non serve mai a
  tarare.
- Un seme di verifica di cui hai letto la misura è consumato: per le prove
  successive vale come taratura.
- Un numero è consumato per ogni generatore del progetto: un seme di
  verifica è nuovo in tutto il registro dei semi (`semi.md`, accanto a
  `stato.md`; modello in `modelli/semi.md`). Lo prenoti lì prima della
  prova; il registro dice per ogni seme l'uso e la prova, e lo aggiorni
  alla chiusura.
- Il registro si consulta per seme o per prova (`grep`); non si legge
  all'avvio.
- Un progetto con il registro ancora in una sezione di `progetto.md` lo
  tiene lì: lo script di controllo legge la sezione finché `semi.md` non
  esiste.
- Anche i casi di verifica si consumano: `progetto.md` tiene per ogni banco
  una scorta di casi mai usati. Quando non basta più per una prova,
  scriverne di nuovi è una voce del backlog, prima della prossima prova che
  conta.

**Un LLM nella prova.**

- Un LLM a pagamento solo se l'utente l'ha autorizzato in questa
  sessione (modelli e tetti in `progetto.md`). Il tetto lo impone il codice,
  non il prompt.
- La chiave passa al solo processo, mai stampata, salvata o scritta nei
  log; dopo la prova si verifica che non compaia in nessun file.
- Verso qualunque modello solo dati sintetici.
- Registra ogni input degli strumenti (SQL compreso): senza, un errore del
  modello non si può spiegare.
- Il costo effettivo va nell'esito.

**Misure non deterministiche** (un agente LLM, un sistema sotto carico). Una
sola esecuzione per variante non basta.

- Prima di correggere misura la variabilità a codice fermo (almeno due
  esecuzioni) e scrivi la forbice nell'esito.
- Strumenta prima di correggere: un fallimento che la traccia non spiega
  non si corregge.
- Una correzione è attribuibile solo se la traccia mostra che è scattata
  nelle esecuzioni migliorate; un miglioramento dentro la forbice non è un
  miglioramento.

**Ciò che non è girato.** Un caso che non è girato (un timeout, una quota,
un crollo dell'harness) resta nel conto come fallito, oppure la prova si
ripete: toglierlo misura un banco più piccolo di quello dichiarato.
