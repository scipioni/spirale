# Spirale: due modi e cicli di miglioramento

Parte della procedura di `SKILL.md`. Si legge quando il profilo di
`progetto.md` dichiara i due modi di lavoro: all'avvio e prima di aprire un
ciclo di miglioramento.

**Perché due modi.** Il modo pesante (iterazioni, change OpenSpec, prove con
criterio scritto prima, revisioni) protegge dove un errore costa caro e non
si vede: garanzie, numeri, dati, sicurezza. Applicato a interfaccia,
esperienza d'uso o comportamento di un agente costa più di quanto protegge e
non vede ciò che conta: un prodotto può superare tutti i traguardi ed essere
inusabile.

**Il modo leggero.**

- modifiche dirette, con i test che servono, senza change né revisioni;
- provate su un'istanza sempre accesa che la persona può usare; prove
  automatiche e misure non girano mai lì ma su un'istanza usa e getta, e i
  comandi che ripuliscono o ricreano un'istanza rifiutano quella della
  persona se non lo si chiede in modo esplicito;
- ciclo breve con la persona: si mostra, si corregge, si rimostra;
- un solo elenco vivo dei difetti (indicato in `progetto.md`), aggiornato a
  ogni passo, al posto di voci Q, `ESITO.md` e voci di diario per ogni
  modifica;
- sistemi simili e fonti esterne come lezioni filtrate con le finalità del
  progetto, mai da copiare.

**Il confine.** Le aree di ciascun modo le decide l'utente e stanno in
`progetto.md`. Una modifica leggera che tocca un'area pesante (un controllo,
un dato, una garanzia) si ferma: diventa una change o una voce Q. Per un
incremento che cade tutto in un'area leggera l'utente può fissare come
punto d'arrivo una prova d'uso, al posto dei criteri di LCA. Il diario
registra solo gli eventi che contano (una decisione, la chiusura di un
ciclo), non ogni passo.

**Cicli di miglioramento.** Il modo leggero non ha traguardi, e senza un
punto d'arrivo si corregge all'infinito. Prima di aprire un ciclo (rafforzare
un agente, rendere più veloce una pagina) scrivi il **criterio di fine** e
fallo confermare all'utente:

- le misure e le soglie, con quante esecuzioni consecutive le devono
  soddisfare (per le misure non deterministiche vedi `banco.md`);
- ciò che non deve peggiorare;
- un tetto di tempo o di spesa.

Ogni correzione si misura prima e dopo sullo stesso banco. Raggiunto il
criterio, il ciclo si chiude con un evento nel diario. Se tre giri di
correzione di fila non spostano la misura oltre la forbice, il ciclo si
ferma e torna all'utente con le cause trovate.

**Il banco del ciclo.** Un ciclo che misura su un banco ne segue le regole
(`banco.md`): casi di taratura e di verifica separati, scorta di
casi mai usati, banco fedele al prodotto. Un caso guardato per correggere
diventa di taratura.

**Il costo del ciclo.** In un ciclo il tempo va nelle misure, non nel codice:
una misura non deterministica va ripetuta, e ogni correzione della coda
lunga ne mostra un'altra. Perché il ciclo non si allunghi da solo:

- **banco a due velocità**: per capire se una correzione funziona basta
  una prova rapida sui soli casi che fallivano; i giri completi e
  consecutivi servono solo a chiudere il criterio di fine;
- **correzioni a pacchetti**: si raccolgono le cause di più giri e si
  correggono insieme, poi si misura una volta, invece di un giro per
  correzione;
- **misure indipendenti in parallelo**, quando non si contendono la stessa
  risorsa;
- **scrittura proporzionata**: una riga per correzione nel registro del
  ciclo; la nota di passaggio e il diario a fine giornata o alla chiusura.
