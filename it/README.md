# Spirale: progettare per evidenze

Un metodo per costruire la specifica di un progetto con un agente, verificando ogni scelta prima di scrivere il codice.

[![Spirale: il metodo in una pagina](docs/spirale.svg)](docs/spirale.pdf)

*Il metodo in una pagina: [PDF A4](docs/spirale.pdf) · [SVG](docs/spirale.svg) · con più dettaglio: [PDF A3](docs/spirale-a3.pdf) · [English](../README.md)*

La procedura operativa è una skill per Claude Code, in `it/.claude/skills/spirale/` (versione italiana; quella inglese è in `.claude/skills/spirale/`): si copia nel proprio progetto, si compila `progetto.md` e si lancia con `/loop /spirale`. Gira anche in opencode, che legge la stessa cartella: la sezione «Harness» di `progetto.md` dice come ciascun agente ferma il ciclo, lancia i sottoagenti e carica la nota di passaggio. Vedi [Avvio su un nuovo progetto](#avvio-su-un-nuovo-progetto).

## In sintesi

```mermaid
flowchart LR
  subgraph P["Persona"]
    direction TB
    P1["Scopo, principi,<br/>condizioni di successo"]
    P2["Risponde alle domande U,<br/>conferma le revisioni d'impegno,<br/>autorizza le spese"]
  end
  subgraph S["Spirale · un giro = un'iterazione = un commit"]
    direction LR
    A["1 · Scelta<br/>la questione aperta più rischiosa<br/>RE = Prob. × Imp."] --> B["2 · Criterio<br/>ipotesi e soglia,<br/>fissate prima di eseguire"]
    B --> C["3 · Evidenza<br/>inventario · ricerca ·<br/>prototipo · differenziale"]
    C --> D["4 · Verdetto<br/>verifica indipendente<br/>quando pesa"]
    D --> E["5 · Specifica<br/>da verificare → verificato,<br/>decisioni D, nuove questioni"]
    E -- "giro successivo" --> A
  end
  P1 -- "LCO" --> A
  E -- "ogni 5 giri, dopo LCA<br/>alla terza change archiviata:<br/>revisione d'impegno" --> P2
  P2 -- "rotta confermata<br/>o corretta" --> A
  E -- "LCA: nessuna questione A aperta,<br/>ogni decisione coperta,<br/>prova completa" --> Z(["Specifica pronta<br/>per l'implementazione"])
  Z -- "piano delle change" --> O(["OpenSpec:<br/>change → codice → IOC"])
```

Un agente lavora in ciclo, una questione alla volta. A ogni giro sceglie la questione più rischiosa ancora aperta, la risolve con un'evidenza (un piccolo prototipo, una fonte primaria, lo studio di un sistema di riferimento) e aggiorna la specifica. La persona decide scopo, principi, requisiti e spese; l'agente decide le scelte tecniche. Il ciclo finisce a un traguardo dichiarato, quando la specifica è pronta per l'implementazione.

Il prodotto è **la specifica**, non il codice: i prototipi sono usa e getta e servono solo a decidere.

**Quando usarlo**

- progetto nuovo con molte incertezze tecniche (architettura, librerie, prestazioni, sicurezza);
- rifacimento di un sistema esistente da replicare nelle funzioni (il «riferimento»);
- scelta tra tecnologie da motivare con misure e fonti, non con preferenze.

**Quando non usarlo**

- piccole modifiche a codice già in produzione e coperto da test;
- domande di prodotto o di mercato, che nessun prototipo tecnico risolve;
- progetti in cui la specifica è già decisa e serve solo implementarla: lì si parte direttamente da OpenSpec.

## Principi

1. **Evidenze prima delle opinioni.** Ogni affermazione tecnica della specifica dice da dove viene: un prototipo, una fonte, oppure che è ancora da verificare.
2. **Il rischio decide l'ordine e la quantità di lavoro.** Prima ciò che, se fosse falso, cambierebbe di più la specifica; un rischio piccolo non merita un prototipo.
3. **Criterio fissato prima di misurare.** Domanda, ipotesi e soglia di successo si scrivono prima di eseguire e non si cambiano dopo aver visto i risultati.
4. **Una questione per iterazione, un commit per iterazione.** Il ciclo si può interrompere e riprendere in qualunque momento.
5. **Prototipi minimi e usa e getta.** Ognuno dimostra una sola cosa, con dati sintetici e versioni fissate.
6. **Semplificare vale quanto aggiungere.** Revisioni periodiche tolgono ciò che le evidenze hanno reso superfluo.
7. **Autonomia tecnica, decisioni umane.** Scopo, principi, requisiti, spese e credenziali restano alla persona.
8. **Un esito negativo è un risultato.** «Smentita» e «non concluso» cambiano la specifica quanto «confermata».
9. **C'è un traguardo.** Il ciclo non affina all'infinito: dichiara quando la specifica è pronta e si ferma. Anche un ciclo di miglioramento fuori dalla spirale parte con il suo criterio di fine.
10. **Riservatezza.** Nessun dato reale nel repository; sui sistemi reali solo letture, metadati e conteggi; ricerche web con soli termini tecnologici generici.

## Gli artefatti

Tutto lo stato del metodo vive in file versionati nel repository: nessuna memoria resta nella testa dell'agente o in una chat. I percorsi sono quelli predefiniti; ogni progetto li dichiara nel proprio `progetto.md`.

| File | Contenuto | Chi lo scrive |
| --- | --- | --- |
| `docs/architettura.md` | la specifica: scopo, principi, architettura, decisioni D numerate, questioni aperte, fuori ambito | l'agente; scopo e principi solo su decisione della persona |
| `docs/affinamento/stato.md` | traguardi, backlog con il rischio di ogni questione (Q), domande per la persona (U), rischi accettati, piano delle change, contatori | l'agente |
| `docs/affinamento/stato-archivio.md` | voci chiuse e domande decise, tolte da `stato.md` a ogni revisione di coerenza e, dopo LCA, a ogni archiviazione di una change, perché resti leggero; si consulta per ID, mai per intero | l'agente |
| `docs/affinamento/diario.md` | una voce per iterazione o per evento fuori iterazione, solo in coda, mai riscritta; tiene le ultime voci, e le più vecchie passano senza modifiche in `diario/AAAA-MM.md` a ogni revisione di coerenza | l'agente |
| `docs/affinamento/revisioni/R<NN>.md` | revisioni d'impegno: una pagina per la persona a ogni revisione di coerenza | l'agente; la persona conferma |
| `docs/affinamento/riferimento.md` | dove sta il sistema di riferimento, come si accede, cosa è permesso fare | la persona |
| `docs/affinamento/parita.md` | inventario funzionale del riferimento e copertura nella specifica; dopo LCA anche nel prodotto (change e specifiche archiviate), aggiornata a ogni archiviazione | l'agente |
| `docs/affinamento/semi.md` | se il banco è generato da un seme: il registro dei semi, una riga per seme e per prova con il suo uso (taratura o verifica); si consulta per seme o per prova, non si legge all'avvio | l'agente |
| `prototipi/NNN-slug/` | codice del prototipo, `ESITO.md`, un comando unico per rieseguire | l'agente |
| `prototipi/banco.csv` | se c'è: il banco di riferimento, cioè i dati usati da più prototipi in un solo file versionato (CSV o JSON), con una colonna che dice se la riga è di taratura o di verifica; prototipi e test del prodotto lo leggono, non lo ricopiano | l'agente |
| `openspec/` | dopo LCA: le change (proposta, specifiche, design, task) e le specifiche di comportamento archiviate | l'agente, fuori dal ciclo; la persona conferma |
| `.claude/skills/spirale/` | `SKILL.md` (la procedura, uguale per tutti i progetti) con le sue sei parti lette solo quando servono (`dopo-lca.md`, `revisioni.md`, `banco.md`, `deleghe.md`, `due-modi.md`, `sessioni.md`), `progetto.md` (ciò che è specifico del progetto; il suo profilo dice quali caratteristiche ha il progetto, e una riga «no» spegne le regole di quella caratteristica), `criteri.md` (criteri di scelta tecnologica), `modelli/` (con `controlla.py`, lo script di controllo, `archivia-diario.py` e `costo-sessioni.py`) | la persona; evolve con le lezioni |
| `HANDOFF.md` | nota di passaggio tra sessioni; per traguardi, backlog e domande rimanda a `stato.md` | l'agente, quando il ciclo si ferma |

Lo **script di controllo** (`modelli/controlla.py`, solo libreria standard) verifica la parte meccanica: contatore delle iterazioni e voci del diario, ogni `[da verificare]` con la sua voce o un rischio accettato, D e Q citate esistenti e ogni D coperta, `ESITO.md` completi, semi di verifica contro il registro dei semi e un seme riusato tra prove o generatori, `stato.md` che cresce (dice le sezioni più grandi), `diario.md` o una voce del diario oltre il suo tetto, uscite grezze versionate oltre 500 KB e, dopo LCA, il piano delle change, le condizioni di successo nella change che le misura, le change archiviate dall'ultima revisione di coerenza e i cancelli delle voci aperte. Esce con 1 sugli errori. L'agente lo lancia prima di ogni commit e a ogni revisione di coerenza. Il diario si legge su `diario.md` e sui suoi file per mese insieme. Con `--contesto` lo stesso script stampa ciò che serve per cominciare un'iterazione (contatori, voci aperte per priorità, change non archiviate, ultime voci del diario) o, dati alcuni ID, ogni riga che li cita con `file:riga`: la procedura legge per ID e non apre nessun archivio per intero. Senza ID comincia con una riga `da leggere:` con le parti della skill da leggere ora: `dopo-lca.md` se LCA è confermato, `revisioni.md` se una revisione è dovuta o aspetta, `due-modi.md` e `sessioni.md` se il profilo di `progetto.md` non dice «no». Quando i file mostrano un motivo per fermare il ciclo (criteri LCA 1–4 soddisfatti, nulla di aperto e nessuna change da costruire, tre iterazioni senza progressi, una revisione d'impegno dovuta mentre aspetta la «proposta LCA»), `--contesto` chiude con una riga `STOP:` ed esce con 3: l'harness la traduce nel suo modo di fermarsi, e un ciclo esterno legge il codice d'uscita. In questo repository lo script ha i suoi test (`python3 tests/test_check.py`): un progetto minimo su cui deve passare e varianti rotte su cui deve fallire, in entrambe le lingue; una regola nuova nello script arriva con il suo caso.

## Il ciclo di un'iterazione

```mermaid
flowchart TD
  A["0 · Avvio<br/>legge progetto, stato, diario; integra i messaggi"] --> B["1 · Scelta<br/>la voce aperta a rischio più alto"]
  B -- "ogni 5 iterazioni;<br/>dopo LCA alla terza change archiviata" --> R["Revisione di coerenza<br/>semplifica, rivede rischi e traguardi,<br/>scrive la revisione d'impegno"]
  B --> C["2 · Tipo e criterio<br/>tipo di lavoro; domanda, ipotesi, soglia di successo"]
  C --> D["3–5 · Lavoro<br/>riferimento, ricerca su internet, prototipo"]
  D --> E["6 · Verdetto<br/>contro il criterio; verifica indipendente se pesa"]
  E --> F["7 · Specifica e chiusura<br/>marcatori, decisioni D, nuove questioni;<br/>stato, diario, un solo commit"]
  R --> F
  F --> H{"Arresto?"}
  H -- "no" --> A
  H -- "traguardo LCA" --> S["Proposta di passare all'implementazione"]
  H -- "serve la persona" --> T["Domande e revisione da confermare"]
```

Ogni invocazione esegue una sola iterazione e lascia il repository coerente. Il passo 7, l'aggiornamento della specifica, è quello che conta: un'iterazione che non cambia la specifica non ha prodotto nulla.

## Rischio e priorità

Ogni voce del backlog porta l'esposizione al rischio `RE = Prob. × Imp.`, stimata quando nasce e rivista a ogni revisione di coerenza.

| | 1 | 2 | 3 |
| --- | --- | --- | --- |
| `Prob.`: probabilità che l'ipotesi sia falsa | fonti concordi o già provato | indizi, ma nessuna prova sul caso | nessuna evidenza |
| `Imp.`: impatto sulla specifica se lo è | una riga | una sezione | architettura, principi o più decisioni |

| Priorità | Quando | Lavoro |
| --- | --- | --- |
| A | blocca altre voci o un criterio del traguardo, oppure `RE ≥ 6` | prototipo o differenziale |
| B | `RE` 3 o 4 | ricerca, prototipo se le fonti non bastano; si chiude solo con un'evidenza, o si rinvia con il motivo |
| C | `RE ≤ 2` | ricerca o annotazione, nessun prototipo |

A parità di priorità si sceglie la voce più economica da provare.

## Tipi di iterazione

| Tipo | Quando | Come | Esito |
| --- | --- | --- | --- |
| Inventario | capire cosa fa il riferimento in un'area | lettura del codice (delegata a un sottoagente con domande precise), query aggregate in sola lettura | righe in `parita.md`; le lacune diventano voci di backlog |
| Ricerca | scegliere tra tecnologie o approcci | fonti primarie, versione stabile e data, manutenzione, licenza; sempre anche l'alternativa più semplice | confronto con fonti datate, scelta motivata |
| Prototipo | verificare un'ipotesi tecnica | codice minimo su dati sintetici | misure reali e verdetto |
| Differenziale | verificare che un comportamento replichi il riferimento | stesso input sul riferimento (o su una sua ricostruzione sintetica) e sul prototipo | confronto degli output, cella per cella |
| Revisione di coerenza | ogni 5 iterazioni; dopo LCA anche alla terza change archiviata (la conta lo script di controllo), se arriva prima | rilettura dell'intera specifica, dei rischi e dei traguardi | specifica riallineata e revisione d'impegno |

I tipi si possono combinare (ricerca e prototipo è il caso più frequente); il criterio resta uno solo.

## Criterio, prototipo, verdetto

Un'evidenza vale solo se il criterio di successo è stato scritto prima di raccoglierla.

- **Prima di lavorare**, in `prototipi/NNN-slug/ESITO.md`: domanda, ipotesi e un criterio a **punti numerati**, ognuno misurabile con la sua soglia, con i dati che servono a stimare (taratura) e quelli che servono a controllare (verifica).
- **Lettura più severa**: un punto ambiguo vale nella lettura più severa. Un criterio reinterpretato dopo aver visto i dati si dichiara in `ESITO.md` e porta il verdetto al più a «parziale».
- **Taratura e verifica separate**: un controllo fatto sui dati usati per tarare è «in campione» e non conta per i traguardi. I dati di riferimento usati da più prototipi stanno nel banco versionato, una riga per dato, marcata di taratura o di verifica. Se il banco è generato da un seme, i semi di taratura e quelli di verifica sono dichiarati in `progetto.md`, e un seme di verifica non serve mai a tarare. Un seme di verifica di cui si è letta la misura è consumato: per le prove successive vale come taratura, e il registro dei semi (`semi.md`, accanto a `stato.md`) lo dice.
- **Anche casi ed esaminatore**: la separazione vale per i compiti e per chi giudica, non solo per i dati. Se la misura usa gli stessi casi su cui si è tarato, con dati nuovi, il verdetto vale per dati nuovi e non per compiti nuovi. Ciò che giudica (valori attesi, persona simulata, script) resta lo stesso tra taratura e misura; se cambia, almeno una ripetizione usa l'originale.
- **Banco fedele al prodotto**: il banco fa scattare le garanzie del prodotto che la misura tocca (controlli, contratti, permessi), con gli strumenti di una persona vera. `progetto.md` dice quali attiva e quali no; una garanzia non attivata è un limite di portata.
- **Scorta di casi di verifica**: i casi si consumano come i semi. Ogni banco ha una scorta di casi mai usati; quando non basta più per una prova, scriverne di nuovi viene prima della prova.
- **Revisione del criterio**: quando la prova conta per un traguardo o per una condizione di successo, o la voce è di priorità A o di impatto 3, prima di eseguire un sottoagente nuovo legge il criterio e cerca che cosa lo farebbe passare a torto (un controllo che non può fallire, casi già usati per tarare, un esaminatore cambiato, un campione troppo piccolo per la soglia). Un difetto del criterio trovato prima costa una correzione; trovato dopo, una ripetizione.
- **Il criterio passa il proprio test**: se viene da una condizione di successo della persona, prima del prototipo lo si applica alla fonte di riferimento (deve passare) e a un modello palesemente sbagliato (deve fallire); se non accade, diventa una domanda U.
- **Minimo**: una sola cosa dimostrata. Niente struttura definitiva, astrazioni o test oltre alla verifica stessa.
- **Riproducibile**: versioni esatte, dati sintetici con seme fisso, un comando unico per rieseguire.
- **Servizi esterni** in container nella cartella del prototipo; a fine iterazione nulla resta in esecuzione.
- **Tempo limitato**: al massimo tre approcci. Se nessuno funziona il verdetto è «non concluso», con il motivo.
- **Output reale** nell'esito: comandi e risultati accorciati, mai riscritti.
- **Un LLM nella prova**: tetto di spesa imposto dal codice, chiavi mai stampate né salvate, solo dati sintetici verso il modello, ogni input degli strumenti registrato.
- **Misure non deterministiche** (un agente LLM, un sistema sotto carico): prima di correggere si misura la variabilità a codice fermo, con almeno due esecuzioni; si strumenta prima di correggere; una correzione è attribuibile solo se la traccia mostra che è scattata, e un miglioramento dentro la forbice non conta.

**Verdetto.** Ogni punto del criterio riceve sì o no. «Confermata» solo se tutti i punti sono sì; «parziale» elenca i punti falliti, e ognuno diventa una voce Q o un rischio accettato dalla persona; gli altri verdetti sono «smentita» e «non concluso».

**Verifica indipendente.** Chi scrive il criterio, esegue e giudica è lo stesso agente. Quando il verdetto pesa (impatto 3, una decisione esistente rivista, un principio toccato, un verdetto «smentita», una voce di priorità A aperta o una change spostata nel piano) l'agente scrive prima in `ESITO.md` il proprio «verdetto prima della verifica», così l'utilità del revisore si può misurare. Poi un sottoagente nuovo rilegge criterio, codice e output **senza conoscere il verdetto** e ne dà uno suo, con un mandato avversario: cerca il difetto che lo rovescerebbe (un caso non provato, un controllo che non può fallire, dati di taratura usati come verifica). Per impatto 3 il revisore è un umano o un modello di un'altra famiglia, se `progetto.md` ne indica uno. In `ESITO.md` si annotano i difetti trovati e cosa è cambiato. Un disaccordo non risolto porta il verdetto a «parziale».

**Portata del verdetto.** I difetti che il revisore trova sono di due specie. Un difetto di conteggio (un numero sbagliato, uno script che controlla meno di quanto dichiara) si corregge. Un difetto di portata dice che la prova dimostra meno di quanto chiede la domanda: stessi casi per tarare e verificare, esaminatore cambiato, correzioni provate fuori dal prodotto, campione al limite della soglia. O si ripete la misura togliendolo, oppure va nella riga «Portata» del verdetto, con la voce Q che lo chiude. Un revisore concorde non basta: per un traguardo o per la misura di una condizione di successo, un verdetto con un limite di portata vale «parziale» finché la voce non è chiusa o la persona non accetta il rischio. Le revisioni d'impegno contano le verifiche per specie: quante concordi, quante con difetti di conteggio, quante con limiti di portata, e quante revisioni del criterio l'hanno corretto prima dell'esecuzione.

**Deleghe e livelli di modello.** Il giudizio resta al modello della sessione; il lavoro lungo e ben delimitato può andare a un sottoagente con un modello più economico. `progetto.md` associa tre livelli (economico, intermedio, principale) ai modelli e i compiti ai livelli. La lettura del riferimento, la ricerca su internet e, a criterio scritto, la scrittura e l'esecuzione del prototipo possono scendere di livello. La scelta della questione, il criterio, il verdetto, l'aggiornamento della specifica e le decisioni delle revisioni restano all'agente principale; la lettura di una revisione di coerenza può andare a un revisore nuovo. La revisione del criterio, la verifica indipendente e quella lettura non usano mai un modello più debole: un revisore più debole concorda più facilmente. I ruoli che tornano (revisore, chi misura, un'area del prodotto) si definiscono una volta come sottoagenti del progetto, con i limiti di sempre già scritti, così la consegna dice solo il compito. Un sottoagente riparte senza contesto, quindi si delega solo il lavoro lungo, e ciò che può fare lo script di controllo non si dà a un modello. La consegna è breve (il compito, ID e percorsi, che cosa restituire: non il testo di file che il sottoagente può aprire), e un sottoagente si sorveglia ogni 15-20 minuti invece di aspettarlo per ore. Prima di usare un risultato delegato l'agente lo controlla a campione (alcuni `file:riga`, la fonte che decide la scelta, il comando del prototipo rieseguito; per un'implementazione delegata riesegue lui i test). Il diario registra ogni delega come usata, corretta o rifatta, e le revisioni d'impegno le contano per compito: due corrette o rifatte dalla revisione precedente portano quel compito al livello superiore.
Sezioni di `ESITO.md`: domanda; ipotesi e criterio di successo a punti; ricerca (fonti con URL e data); prototipo (comando, ambiente); risultati; verdetto, con il verdetto prima della verifica, i punti falliti e la portata; verifica indipendente; impatto sulla specifica; nuove questioni.

## Aggiornare la specifica

Le modifiche sono chirurgiche e lasciano traccia.

| Marcatore | Significa |
| --- | --- |
| `[da verificare]` | ipotesi non ancora provata: ha una voce di backlog |
| `[verificato: P-NNN]` | provata da un prototipo, con misure in `prototipi/NNN-*/ESITO.md` |
| `[documentato: fonte]` | verificata solo su fonti |
| `[provvisorio: in attesa di decisione]` | scelta temporanea su una questione che spetta alla persona |

- **Ipotesi smentita**: la sezione si riscrive con l'alternativa scelta; il testo vecchio non resta accanto al nuovo.
- **Nuova scelta tecnica**: una riga nel registro delle decisioni (`D<n>`, decisione, perché, rimando al prototipo). Una decisione rivista aggiorna la sua riga, e il diario dice cosa è cambiato e perché.
- **Nuove questioni**: nella specifica e nel backlog, con il loro rischio.
- **Stato in testa**: «bozza N» e data.

Chi apre la specifica vede subito che cosa è provato, che cosa è deciso e che cosa è ancora un'ipotesi.

## Traguardi e revisioni d'impegno

Il ciclo genera questioni più in fretta di quanto le chiuda: senza un traguardo non finisce mai. I traguardi della specifica sono due, registrati in testa a `stato.md`; un terzo, IOC, chiude l'implementazione (sezione seguente).

- **LCO, obiettivi.** Scopo, principi, fuori ambito e **condizioni di successo** confermati dalla persona. Le condizioni di successo dicono cosa deve essere vero perché il progetto riesca per ciascuno stakeholder: rendono espliciti i principi che altrimenti il ciclo non vede. Se il prodotto ha un'interfaccia, almeno una condizione riguarda l'uso: diventa una voce di backlog con il suo rischio, e il prototipo d'interfaccia si fa solo se il rischio lo giustifica. Le condizioni di successo sono numerate (`CS1`, `CS2`…) e nella specifica portano la loro misura: a LCA ognuna ha un test, un banco o una prova `P-NNN`, oppure un rischio accettato.
- **LCA, architettura.** La specifica è pronta per l'implementazione quando valgono tutte:
  1. nessuna voce aperta di priorità A;
  2. nessun `[da verificare]` architetturale senza una voce o un rischio accettato;
  3. ogni decisione D coperta da un prototipo, da una fonte o da una decisione della persona; una D nata dentro una change, dai test di quella change archiviata;
  4. una prova dall'inizio alla fine con il modello di produzione, sul banco dichiarato in `progetto.md` (casi, ripetizioni per modello, soglia di ammissione, dati o semi di taratura e di verifica), con verdetto «confermata» (o «parziale» se ogni punto fallito è un rischio accettato), e almeno una verifica su dati non usati per tarare o una prova reale, oppure un rischio accettato; una prova su un banco più piccolo di quello di una condizione di successo è a sua volta un rischio accettato; il verdetto conta per il traguardo solo con la portata piena;
  5. l'ultima revisione d'impegno confermata.

Ogni criterio non soddisfatto ha una voce di backlog che lo chiude. Un **rischio accettato** è una riga della sezione «Rischi accettati» di `stato.md` (rischio, cosa tocca, data), che l'agente scrive solo dopo la risposta della persona: citare il rischio in una revisione non basta. Raggiunti i criteri 1–4 il ciclo si ferma e propone l'implementazione; le questioni che emergono dopo vanno in «Dopo LCA» e non bloccano.

**Voci nuove dopo LCA.** Ogni voce nuova dichiara quali principi P, decisioni D o prove (P-NNN) tocca. Se non ne contraddice nessuna va in «Dopo LCA». Se ne contraddice una, non può stare lì: o diventa di priorità A e riapre LCA (il criterio 1 torna falso), oppure entra in un **incremento** successivo. Ogni voce A o B di «Dopo LCA» dice nel testo prima di quale change va chiusa: una change archiviata con quella voce ancora aperta è un errore dello script di controllo. Dopo LCA il criterio 1 si legge sulle voci del perimetro del LCA: una voce A nuova non lo riapre, se non contraddice nulla, ma tiene il suo cancello.

**Incrementi.** Una funzione che cambia principi o decisioni provate si raccoglie in un incremento, con i suoi traguardi: un LCO (scopo dell'incremento confermato dalla persona) e un LCA con gli stessi cinque criteri, limitati alle voci dell'incremento. L'incremento si affina con lo stesso ciclo, dopo che l'implementazione del traguardo precedente gli ha dato una base; il traguardo raggiunto resta valido per ciò che copre. Un incremento senza incertezze tecniche lo dichiara («nessuna voce A o B») e la persona lo conferma: nessun traguardo si segna raggiunto senza i suoi criteri. Quando un incremento si apre, ogni criterio dei suoi traguardi ha subito la voce o la domanda U che lo chiude, prova dall'inizio alla fine compresa; le sue change entrano nel piano al suo LCA, e si chiude con il suo IOC.

**Revisione d'impegno.** A ogni revisione di coerenza (ogni cinque iterazioni; dopo LCA anche alla terza change archiviata, se arriva prima; un'iterazione mirata la può rimandare una volta sola) l'agente scrive una pagina per la persona: cosa è cambiato, i cinque rischi principali rimasti, le domande in attesa, lo stato dei traguardi e dei rischi accettati, la proposta per il giro successivo. La persona conferma o corregge la rotta. Al più una revisione resta in attesa. Quando arriva il momento della successiva, il ciclo si ferma se quella in attesa ha domande U aperte, è la «proposta LCA» o propone un cambio di rotta; altrimenti la nuova la sostituisce e ne riporta i cambiamenti, ma una volta sola: se anche la sostituta resta in attesa, il ciclo si ferma. Così il ciclo non si allontana per più di due revisioni da ciò che la persona ha visto, e il silenzio non conferma nulla: le scelte restano provvisorie.

**Dopo LCA la cadenza la tiene il conto delle change.** In testa a `stato.md` un contatore dice quante change sono state archiviate dall'ultima revisione di coerenza. Alla terza lo script di controllo avvisa: la prossima azione è la revisione, prima di proporre altre change; dalla quarta dà errore. Una revisione d'impegno parla dello stato in cui è stata scritta: se quando la persona la conferma nel frattempo sono state archiviate change o sono nate decisioni o domande, l'agente aggiunge in testa alla pagina «Aggiornata al <data>» con l'elenco di ciò che è cambiato, e la conferma vale sulla pagina aggiornata. Ogni revisione d'impegno riporta le misure: righe e byte della specifica e di `stato.md` rispetto alla precedente, e le verifiche indipendenti, contate per specie.

## Dall'LCA al codice: OpenSpec

Al traguardo LCA la spirale ha deciso l'architettura, non il comportamento di dettaglio. L'implementazione procede per **change** con [OpenSpec](https://github.com/Fission-AI/OpenSpec): ogni change ha proposta, specifiche di comportamento (requisiti e scenari), design e task; quando si archivia, le sue specifiche entrano in `openspec/specs/`. I due strumenti si passano il lavoro, non si sovrappongono.

| | Spirale | OpenSpec |
| --- | --- | --- |
| Domanda | quale architettura regge? | cosa deve fare questa modifica? |
| Unità | questione Q → evidenza → decisione D | change → specifiche → codice |
| Prova | prototipo usa e getta, `ESITO.md` | scenari verificati dai test del prodotto |
| Scrive | specifica, `stato.md`, diario, `prototipi/` | `openspec/`, codice del prodotto |
| Non tocca | `openspec/` e il codice del prodotto | scopo, principi e decisioni D |

**Il piano delle change.** Confermato LCA, l'agente scrive in `stato.md`, sezione «Implementazione», l'elenco ordinato delle change che realizzano l'architettura. Ogni riga dice quali decisioni D e voci Q copre: una D che nessuna change copre, e che nessuno ha rinviato, è un pezzo di architettura che non verrà costruito. Lo stesso vale per le condizioni di successo: ognuna sta nella change che la misura sul prodotto, oppure è un rischio accettato, e lo script di controllo dà errore su quelle scoperte. La persona conferma il piano e dà il via; fin dove l'agente prosegue da solo (solo il piano, piano e implementazione, o fino alla pubblicazione, con commit, push e tetto di spesa) lo dice la sezione «Autonomia dopo LCA» di `progetto.md`, e se manca si ferma al piano. Le specifiche di comportamento nascono con le change: la specifica non si converte in blocco. Il piano resta **coerente** se ogni change usa solo ciò che costruiscono lei e le change da cui dipende, e ogni voce Q aperta sta nella change che scrive il codice che tocca: l'agente lo ricontrolla a ogni revisione di coerenza e prima di proporre ogni change, con lo script di controllo per la parte meccanica.

**Il giro di una change.**

1. **Proposta.** Cita le D, i P e le Q che implementa e la sua riga nel piano. Non riapre scelte già provate. Elenca le domande U che lascia aperte e le scelte provvisorie che adotta.
2. **Specifiche.** Requisiti verificabili da un test; descrivono un comportamento, non scelgono l'architettura.
3. **Design.** Riprende le scelte dalla specifica e dagli `ESITO.md` citandoli. Le scelte locali restano nel design; una scelta che vincola altre change diventa una riga D della specifica, che nomina la change che ne dipende; ciò che vincola una sola change resta nel design o nelle specifiche di comportamento. Una voce Q di priorità C può chiudersi nel design; una di priorità B solo con un'evidenza, o si rinvia con il motivo. Una change che tocca una garanzia, un numero o un dato scrive qui il suo criterio di accettazione in punti numerati, prima del codice, e un sottoagente nuovo lo rivede; i test nuovi si eseguono prima sul codice com'era, dove devono fallire. Il criterio copre solo ciò che la change può rompere (punti misurabili sulle garanzie che tocca), non una seconda specifica: circa 40 righe come misura indicativa, oltre il design dice perché.
4. **Realizzazione e archiviazione.** I prototipi sono evidenze, non fondamenta: il codice del prodotto si scrive dalle specifiche, non si copia da `prototipi/`. All'archiviazione ogni D citata dalla change si confronta con il codice scritto e la sua riga si aggiorna dove differisce; si aggiornano il piano e le voci Q in `stato.md`, e ciò che entra nella specifica porta il suo marcatore: la specifica resta vera. Prima di archiviare, i task non completati o si completano o passano a una change nominata, e il design riporta l'esito del criterio punto per punto; le esecuzioni che condividono una risorsa si fanno una dopo l'altra. L'archiviazione sposta in `stato-archivio.md` le voci chiuse e le domande decise, aggiorna la copertura del prodotto in `parita.md` se la change tocca una funzione del riferimento e fa crescere di uno il contatore delle change archiviate.

**La change della prova.** La change che porta la prova di un traguardo (IOC, o il LCA di un incremento) contiene solo la prova: banco, criterio, misure. Correzioni al prodotto e residui delle change precedenti stanno in una change di consolidamento che la precede; il criterio si scrive a prodotto congelato. Se la prova fallisce, la correzione è un'altra change e la prova si ripete con dati di verifica nuovi. Così l'ultima change non diventa il deposito di tutto ciò che è rimasto aperto, e chi corregge il prodotto non lo fa guardando la prova. Lo script avvisa quando una change non archiviata raccoglie più di cinque voci Q aperte.

**Ritorno alla spirale.** Una change si ferma e passa la mano in tre casi.

| Cosa emerge | Dove va |
| --- | --- |
| un'incertezza tecnica che cambia cosa si costruisce e che il design non sa chiudere con le evidenze esistenti | voce Q in «Dopo LCA» e una iterazione (`/spirale <voce>`), con la sua voce nel diario e il suo commit prima dell'archiviazione; il design cita l'`ESITO.md` |
| un principio P o una decisione D che non regge | regola d'ingresso: priorità A e LCA riaperto, oppure un incremento |
| una scelta di prodotto | domanda U per la persona |

Così «evidenze prima delle opinioni» vale anche durante l'implementazione: un rischio non si chiude a tavolino dentro un design.

**Eventi fuori iterazione.** Dopo LCA molto lavoro avviene fuori dalle iterazioni: una decisione della persona, la conferma di una revisione, l'archiviazione di una change, una correzione del piano. Ognuno lascia nel diario una voce «evento» con «Tocca: …» e aggiorna D, domande U e piano, senza contare come iterazione. Una decisione della persona che vincola solo l'implementazione aggiorna la sua riga D; diventa un incremento o riapre LCA solo se tocca un principio, lo scopo o una prova già fatta. Anche qui ciò che entra nella specifica porta il marcatore: `[da verificare]` con una voce, oppure la fonte. L'evento di una change archiviata elenca le scelte provvisorie che ha implementato (le domande U ancora aperte): sono le prime della revisione d'impegno successiva. La nota di passaggio si riscrive a ogni arresto, anche in autonomia, e non si accresce: i dettagli delle change restano nel diario.

**La revisione di coerenza dopo LCA.** Ha un passo in più: la specifica resta architettura. Ciò che le specifiche di comportamento archiviate già definiscono esce dalla specifica, a meno che non sia una decisione o un vincolo tra change: resta il rimando alla spec. Così «semplificare vale quanto aggiungere» si può leggere nelle misure che la revisione d'impegno riporta.

**IOC, capacità operativa.** Il terzo traguardo chiude l'implementazione come LCA chiude la specifica: ogni change del piano archiviata o rinviata dalla persona; nessuna voce di priorità A aperta, o un rischio accettato; la prova dall'inizio alla fine del criterio LCA 4 ripetuta sul prodotto invece che sui prototipi, con lo stesso banco e la stessa soglia; ogni condizione di successo misurata sul prodotto, o un rischio accettato; conferma della persona. Un incremento non aspetta IOC: dichiara su quali change archiviate si appoggia e si affina quando ci sono. Per l'incremento `openspec/specs/` è ciò che il riferimento è stato per il primo giro: il comportamento esistente da cui partire.

**Prova d'uso.** Se il prodotto ha un'interfaccia, IOC chiede anche che una persona dello stakeholder d'uso svolga i compiti principali sul prodotto e lo dica usabile. La prova non aspetta IOC: appena una pagina si può usare, la persona la prova. Tutti i traguardi verificano specifica e numeri; nessuno, senza questa prova, verifica che il prodotto si possa usare.

**Due modi.** Il modo pesante (change, prove con criterio scritto prima, revisioni) protegge garanzie, numeri, dati e sicurezza. Per interfaccia, esperienza d'uso e comportamento di un agente il progetto può dichiarare in `progetto.md` un modo leggero: modifiche dirette con i test che servono, un'istanza sempre accesa per la persona (prove automatiche e misure girano su una usa e getta), ciclo breve con lei e un solo elenco vivo dei difetti. Un ciclo di miglioramento in modo leggero parte con un criterio di fine confermato dalla persona (misure, soglie, ripetizioni consecutive, ciò che non deve peggiorare, un tetto) e si ferma se tre giri di correzione non spostano la misura. Le regole sono in `due-modi.md`.

La configurazione di OpenSpec che porta queste regole dentro ogni artefatto è in `modelli/openspec-config.yaml`.

## Confini dell'autonomia

L'agente non fa domande durante un'iterazione: le scelte tecniche le prende da solo, quelle di prodotto le registra come domande e prosegue con una scelta provvisoria.

| Decide l'agente | Decide la persona |
| --- | --- |
| librerie, versioni, formati, protocolli, configurazioni | scopo, principi, ciò che è fuori ambito, condizioni di successo |
| struttura dei componenti e dei file | requisiti funzionali del riferimento da mantenere o abbandonare |
| rischio e ordine delle voci, nuove voci | qualsiasi spesa e l'uso di credenziali |
| verdetti | conferma delle revisioni d'impegno, rischi accettati, merge e push |

- **Domanda per la persona** (`U<n>` in `stato.md`): la domanda, la raccomandazione con il perché, la scelta provvisoria adottata nel frattempo, la data.
- **Arresto del ciclo**: traguardo LCA raggiunto; nessuna voce aperta; una revisione d'impegno da scrivere con la precedente in attesa e non sostituibile; tre iterazioni di fila senza progressi; un problema che richiede la persona. All'arresto l'agente aggiorna la nota di passaggio, che per traguardi, backlog e domande rimanda a `stato.md` senza ricopiarli, e presenta domande e revisione in attesa.

## Più sessioni in parallelo

Il metodo rende meglio con due sessioni dai ruoli separati: una esegue il ciclo e possiede il repository, l'altra fa da regia con la persona. La regia trova ciò che il ciclo non vede, perché guarda la specifica da fuori. L'esecutrice può anche essere un sottoagente lanciato dalla regia: le regole sono le stesse.

| | Sessione esecutrice | Sessione di regia |
| --- | --- | --- |
| Lancio | `/loop /spirale` | conversazione normale con la persona |
| Scrive nel repository | sì, un commit per iterazione | solo file propri e gli eventi delle decisioni che la persona prende con lei, con commit limitati a quei file |
| Compiti | iterazioni, prototipi, specifica | spiegare lo stato, cercare lacune, fare ricerche, raccogliere le decisioni della persona |

Regole pratiche:

1. La regia non lascia file modificati nell'albero di lavoro: o non tocca nulla, o committa subito i soli file suoi. Un albero sporco ferma l'iterazione successiva.
2. Ogni messaggio all'esecutrice è autosufficiente: contesto, decisione della persona con la data, voce di backlog con tipo e criteri di misura, fonti già consultate.
3. L'esecutrice integra i messaggi all'inizio dell'iterazione successiva, nel proprio commit.
4. Una decisione che la persona prende con la regia la registra la regia stessa, come evento, e vale come decisa. Una che viaggia solo in un messaggio resta provvisoria finché la regia non la registra o la persona non la conferma nella sessione esecutrice. Spese e credenziali non passano mai dai messaggi.
5. La regia verifica l'esito su diario, backlog e git, e riesegue lei i test del lavoro delegato, non sulla parola.
6. Le operazioni che riscrivono la storia o rinominano la skill si fanno a ciclo fermo.

## Avvio su un nuovo progetto

Il lavoro umano sta quasi tutto all'inizio.

- [ ] Scrivere la specifica iniziale: scopo, principi, glossario, architettura di massima, fuori ambito; ogni ipotesi tecnica marcata `[da verificare]`.
- [ ] Scrivere **tutti** i principi che contano, anche quelli che sembrano ovvi, e le condizioni di successo: il ciclo ottimizza solo ciò che trova scritto.
- [ ] Copiare la cartella `it/.claude/skills/spirale/` di questo repository nel proprio progetto e compilare `progetto.md`: profilo (riferimento, LLM, banco da semi, più sessioni, due modi, interfaccia), percorsi, sezioni della specifica, ramo, riservatezza, ambiente dei prototipi, modelli autorizzati (anche un revisore di un'altra famiglia, se c'è), modelli per compito per il lavoro delegato, definizione della prova dall'inizio alla fine (banco, casi, ripetizioni per modello, soglia di ammissione, dati o semi di taratura e di verifica, garanzie attivate dal banco, scorta dei casi di verifica), modi di lavoro, autonomia dopo LCA.
- [ ] Se c'è un sistema da replicare, compilare `riferimento.md`: dove sono sorgenti e istanze, come si accede in sola lettura, che cosa è vietato, con quali nomi anonimi citarle.
- [ ] Creare il ramo di lavoro.
- [ ] Lanciare una sola iterazione: inizializza traguardi, backlog e diario.
- [ ] Osservare una o due iterazioni complete, con lo script di controllo che non dà errori, poi avviare il ciclo.
- [ ] Confermare le revisioni d'impegno e rispondere alle domande U; al traguardo LCA, rivedere la specifica e fare il merge.
- [ ] Dopo LCA: `openspec init`, compilare `openspec/config.yaml` dal modello `modelli/openspec-config.yaml`, far scrivere il piano delle change (`/spirale`) e confermarlo.

```sh
# dal proprio progetto, con questo repository clonato accanto
mkdir -p .claude/skills && cp -r ../spirale/it/.claude/skills/spirale .claude/skills/
# facoltativo: il corredo per la nota di passaggio (unire settings.json se esiste già)
cp -rn ../spirale/it/.claude/commands ../spirale/it/.claude/hooks ../spirale/it/.claude/settings.json .claude/
$EDITOR .claude/skills/spirale/progetto.md

git switch -c affinamento
claude            # poi: /spirale           (una iterazione)
                  #  oppure: /loop /spirale   (ciclo autonomo, una sessione sola)
sh .claude/skills/spirale/modelli/ciclo.sh   # ciclo autonomo, una sessione per iterazione (claude -p), fino a STOP
# con opencode invece: gli agenti dei livelli e il corredo, poi il ciclo esterno
mkdir -p .opencode/agents && cp ../spirale/it/.claude/skills/spirale/modelli/opencode/agents/*.md .opencode/agents/
cp -rn ../spirale/it/.opencode/commands ../spirale/it/.opencode/plugins .opencode/   # facoltativo: nota di passaggio
SPIRALE_AGENT=opencode sh .claude/skills/spirale/modelli/ciclo.sh   # lo stesso ciclo, con opencode run
cat docs/affinamento/stato.md         # traguardi, backlog, domande in attesa
ls docs/affinamento/revisioni/        # revisioni d'impegno da confermare
tail -30 docs/affinamento/diario.md   # ultime iterazioni
python3 .claude/skills/spirale/modelli/controlla.py --contesto       # a che punto è il ciclo, in una pagina
python3 .claude/skills/spirale/modelli/controlla.py --contesto Q12   # ogni riga che cita una voce
python3 .claude/skills/spirale/modelli/controlla.py   # controllo meccanico di stato, diario, specifica ed esiti
```

## La nota di passaggio

Il ciclo si ferma e riparte tra una sessione e l'altra, quindi il repository contiene anche un piccolo corredo per il passaggio di consegne, indipendente dalla skill:

- **`/handoff`** (`.claude/commands/handoff.md`) aggiorna `HANDOFF.md`, una nota breve nella radice del repository che dice dove si è interrotto il lavoro: stato, git, cosa è in esecuzione, prossimi passi, decisioni, comandi per riprendere. Verifica lo stato reale invece di copiare la nota precedente, la tiene breve e senza segreti, e la committa da sola.
- **Un hook SessionStart** (`.claude/hooks/handoff-start.sh`, collegato in `.claude/settings.json`) carica la nota nel contesto a ogni avvio di sessione, con lo stato di git e un avviso quando la nota è più vecchia dell'ultimo commit o è diventata troppo lunga. Richiede `jq`.

Si copiano i tre file insieme alla skill (in questo repository la versione italiana è sotto `it/.claude/`). Se il progetto ha già un `.claude/settings.json`, la voce `SessionStart` va unita a quella esistente invece di sovrascrivere il file. Per opencode il corredo è `.opencode/commands/handoff.md` (lo stesso comando) e il plugin `.opencode/plugins/handoff-start.ts`, che esegue lo stesso script dell'hook (si copia anche `.claude/hooks/`) e ne aggiunge l'output al prompt di sistema di ogni sessione che non è di un sottoagente; usa l'API dei plugin di opencode 1.x (in questo repository sotto `it/.opencode/`). La skill aggiorna la nota quando il ciclo si ferma; `/handoff` serve quando chiudi tu una sessione.

## Riportare le lezioni

Il metodo migliora con i progetti che lo usano. Quando un progetto chiude un traguardo (LCA, IOC o quello di un incremento), le proposte per il metodo si scrivono in un file del progetto, con le evidenze che le motivano, e tornano in questo repository: qui si valutano e, se reggono, entrano nella skill in entrambe le lingue. La skill porta in testa una riga di versione (ora 1.14), così ogni progetto sa con quale versione del metodo è stato condotto.

## Esperienza sui primi progetti

Sul primo progetto, in una giornata il ciclo ha portato la specifica dalla bozza 1 alla bozza 57.

| Misura | Valore |
| --- | --- |
| Iterazioni | 55 |
| Prototipi | 44 |
| Verdetti | 28 confermate, 8 parziali, 7 smentite, 1 decisione di sola ricerca |
| Revisioni di coerenza | 10 |
| Decisioni tecniche registrate | 33 |
| Questioni chiuse / aperte | 45 / 13 |
| Domande per la persona | 16 |
| Spesa LLM nella prima prova con un modello reale | 0,065 $ per 3 esecuzioni |

**Cosa ha funzionato**

- Le smentite hanno evitato errori costosi: il blocco di sicurezza del database non bastava da solo (sandbox ridisegnata su tre livelli), la modalità di sola lettura di un'estensione lasciava passare scritture (utente di sola lettura reso obbligatorio).
- Il criterio fissato prima ha reso accettabili esiti scomodi, come «pari» invece di «superiore» nel confronto tra due modi di rappresentare la conoscenza.
- La regia separata ha trovato lacune che il ciclo non vedeva: un'estrazione che replicava i database dei clienti, nessuna prova con un LLM vero, sorgenti Excel mai studiate sul piano semantico.

**Limiti e lezioni**

- **Un principio non scritto viene violato.** Il ciclo aveva scelto di copiare tabelle intere perché era veloce; serviva il principio «estrazione minima», aggiunto dalla persona. Da qui le condizioni di successo.
- **Senza traguardo il backlog cresce.** Da 19 a 58 questioni in una giornata: ogni risposta apre domande. Da qui LCA e le priorità per rischio.
- **La persona resta indietro.** Cinquanta iterazioni in poche ore sono più di quanto si riesca a seguire. Da qui le revisioni d'impegno.
- **L'agente giudica sé stesso.** Stesso modello per criterio, prova e verdetto, e sottoagenti della stessa famiglia. Da qui la verifica indipendente e la prova con il modello di produzione.
- **Evidenze, non statistiche.** Banchi sintetici piccoli e una sola esecuzione per variante: indizi forti, non misure.
- **Si verifica la specifica, non l'implementazione.** Il codice vero va comunque scritto e testato.

I correttivi (rischio calcolato, traguardi, revisioni d'impegno, verifica indipendente) sono stati introdotti all'iterazione 55: non sono ancora stati messi alla prova per un ciclo intero.

**Il secondo progetto**

Il metodo è stato poi usato su un secondo progetto, piccolo, dalla specifica all'implementazione. Rilette insieme, le due esperienze mostrano limiti che il primo progetto da solo non faceva vedere:

- **Specifica coerente, prodotto non validato.** La specifica risultava coerente e tracciabile, ma il prodotto non era stato validato contro dati esterni.
- **Verifiche in campione.** Le verifiche si facevano sugli stessi dati usati per tarare.
- **«Parziale» di comodo.** Il verdetto «parziale» diventava una via di mezzo comoda, invece di un elenco di punti falliti da chiudere.
- **Revisori sempre concordi.** I revisori indipendenti hanno sempre confermato il verdetto dell'agente, ma sono serviti a trovare difetti nelle prove.
- **Lavoro fuori iterazione senza regole.** Dopo LCA molte attività (decisioni, conferme, archiviazioni, correzioni del piano) avvenivano fuori dalle iterazioni, senza regole né traccia uniforme.
- **Stato senza limite.** `stato.md` cresceva senza limite, con voci chiuse e righe sempre più lunghe.

Da qui i correttivi della versione 1.2: criterio a punti e lettura più severa, taratura separata dalla verifica, verdetto prima della verifica e revisore con mandato avversario, rischi accettati per iscritto, eventi fuori iterazione, archivio dello stato, banco versionato e script di controllo. Sono tarati su questi due casi; il primo progetto li ha poi messi alla prova nella fase dopo LCA.

**Il primo progetto, dopo LCA** (28–30 novembre 2026, metodo 1.2). Con il via all'implementazione in autonomia il piano è arrivato a 14 change archiviate su 17 in circa due giorni, 9 delle quali in diciannove ore senza una revisione: 331 task su 333 completati, circa 3 $ di spesa per i modelli su un tetto di 20 $. Il ritorno alla spirale dalle change ha funzionato (cinque prototipi chiesti da una change, due smentite che hanno cambiato il disegno prima dei dati reali, nessuna voce B chiusa senza evidenza). Il ritmo del metodo si è rotto, perché dopo LCA nessuna procedura lo teneva:

| Misura | Valore |
| --- | --- |
| Change archiviate dall'ultima revisione di coerenza (regola: tre) | 9 |
| Decisioni nate nelle change senza una rilettura d'insieme | 46 su 102 |
| `stato.md` con le voci chiuse mai archiviate | 105 KB, 97 righe Q chiuse su 133 |
| Specifica dopo LCA | +42% di righe, +73% in byte |
| Tra una revisione d'impegno scritta e confermata | 20 ore, 9 change |
| Prova completa alla LCA (banco minimo) e sul prodotto (banco completo) | 2 su 2 e 4 su 8 |
| Verifiche indipendenti: concordi sul verdetto, con difetti trovati | 8 su 8, 8 su 8 |

- **Dopo LCA nessuno tiene il ritmo.** La revisione «alla terza change archiviata» stava solo nella skill, che dopo LCA si chiama su richiesta: nove change e cinque iterazioni mirate senza una revisione. L'avviso dello script non fermava nessuno.
- **La persona riconferma il passato.** Una revisione d'impegno confermata venti ore dopo descriveva un prodotto che non esisteva più; le domande U sono state decise dopo che le change che le implementavano erano archiviate.
- **Stato e specifica crescono soltanto.** L'archivio dello stato dipendeva dalla revisione; la specifica ha assorbito i dettagli di nove change.
- **La prova della LCA misura poco del prodotto.** Un KPI, sei tabelle, due esecuzioni hanno dichiarato LCA 4 soddisfatto; sul banco completo il prodotto non ha superato la soglia di ammissione.
- **Le condizioni di successo non hanno una misura.** Quattro condizioni confermate alla LCO, nessuna con un test o un banco; l'inventario di parità non è stato più toccato dopo l'inizio dell'implementazione.
- **Il revisore conferma e trova difetti.** Otto verdetti su otto concordi, otto volte difetti reali, e nessun revisore sulla smentita che ha aperto una voce A.

Da qui i correttivi della versione 1.3: revisione agganciata al conteggio delle change (avviso alla terza, errore dalla quarta), archivio dello stato a ogni archiviazione, conferma valida sullo stato descritto, banco della prova dichiarato in `progetto.md`, condizioni di successo numerate e misurate, verifica indipendente estesa alle smentite, la revisione che riporta la specifica all'architettura e ne misura la dimensione, cancelli per le voci aperte dopo LCA.

**Il primo progetto, verso IOC** (30 novembre – 2 dicembre 2026, metodo 1.3). I correttivi della 1.3 hanno tenuto: la revisione scaduta è stata fatta e il contatore è ripartito, `stato.md` è sceso da 105 a 35 KB, una revisione d'impegno è stata confermata sulla pagina aggiornata, la verifica mancante su una smentita è stata recuperata e ha corretto un conteggio. Con 15 change archiviate su 17 e la prova di IOC davanti, sono emersi limiti che riguardano la qualità della prova più che il ritmo:

| Misura | Valore |
| --- | --- |
| Verifiche indipendenti dopo la revisione precedente: concordi, con difetti trovati | 7 su 7, 7 su 7 |
| Prova sul banco completo dopo le correzioni | 7 su 8, «confermata»; correzioni tarate sugli stessi quattro casi della misura, esaminatore reso più indulgente, correzioni applicate fuori dal prodotto |
| Semi di verifica consumati e non registrati | 1 |
| Ultima change del piano | 8 voci Q aperte, 6 con il cancello, 11 capacità modificate insieme alla prova di IOC |
| Condizioni di successo ancora da misurare | 7 su 13, 2 senza una change |
| Avvisi dello script rimasti dopo la revisione | 3, nessuno risolvibile con un'azione ragionevole |

- **Il revisore arriva a prova fatta.** Riceve un criterio congelato e conferma il verdetto alla lettera; i difetti che trova riguardano ciò che il criterio non dimostra, e a quel punto finiscono in una voce B mentre il traguardo resta «sì».
- **«Concorde» non separa niente.** Tutte le verifiche concordi e tutte con difetti: la misura non distingue un numero sbagliato da una prova che dimostra meno di quanto dichiara.
- **Taratura e verifica separate solo sui dati.** Un seme nuovo cambia i dati, non i compiti né chi giudica.
- **L'ultima change raccoglie tutto.** Ogni change ha lasciato i suoi residui alla successiva; l'ultima porta insieme correzioni, residui e la prova del traguardo.
- **Le condizioni di successo non stanno nel piano.** Avevano una misura dichiarata, ma nessuno controllava che una change la facesse: due sono emerse come «fuori da questa change» nella proposta dell'ultima.
- **Un avviso che non si può togliere si ignora.** Le soglie di lunghezza delle righe non hanno mai retto, perché la definizione della questione non ha un altro posto dove stare.

Da qui i correttivi della versione 1.4: revisione del criterio prima di eseguire, portata del verdetto distinta dall'accordo del revisore, taratura e verifica separate anche per casi ed esaminatore, registro dei semi controllato dallo script, la change della prova che contiene solo la prova, le condizioni di successo nel piano delle change, soglie di lunghezza tolte e formato vecchio del diario escluso con `--diario-da`.

**Il primo progetto, dopo IOC** (3–11 dicembre 2026, metodo 1.7). IOC è stata raggiunta con tutti i criteri soddisfatti. Il giorno dopo, la prima prova d'uso della persona ha smentito il prodotto sul lato dell'interfaccia: acerba, senza riscontri, lenta. La persona ha deciso di tenere il metodo pesante solo per garanzie, numeri, dati e sicurezza, e di lavorare in modo leggero su interfaccia, esperienza d'uso e comportamento dell'agente. Il lavoro successivo è stato un ciclo di rafforzamento dell'agente su un banco, con un modello a pagamento e modelli locali più piccoli:

| Misura | Valore |
| --- | --- |
| Traguardi superati prima della prima prova d'uso | LCO, LCA, IOC |
| Correzioni dell'agente in cinque giorni, misurate a gruppi prima e dopo | 32 |
| Stesso codice, stesso banco, tre esecuzioni con un modello locale | 3, 4 e 6 casi su 6 |
| Correzioni non scattate nel giro che sembrava averle confermate | almeno 3 |
| Garanzie del prodotto mai attivate sul banco (la persona simulata non scriveva i file protetti) | 1; attivata, ha fermato 2 errori in 12 sessioni |
| Insiemi di verifica del banco consumati dalle correzioni | 4 su 4 |

- **I traguardi non vedono l'uso.** LCO, LCA e IOC verificavano specifica, numeri e garanzie; nessuno chiedeva a una persona di usare il prodotto.
- **Il metodo pesante non va bene per tutto.** Change, revisioni e diario per ogni ritocco dell'interfaccia rallentavano senza proteggere nulla; la persona ha separato due modi.
- **Una misura non basta con un modello non deterministico.** Lo stesso codice dava da 3 a 6 casi su 6: un giro migliore dopo una correzione non dice che la correzione funziona.
- **Una correzione si conferma nella traccia.** Più di una volta il giro era migliorato ma la correzione non era mai scattata; e finché i rifiuti non erano tracciati, un fallimento non si poteva spiegare.
- **Un ciclo di miglioramento non sa quando fermarsi.** Fuori dalla spirale non c'era un traguardo: il criterio di fine è stato scritto solo quando la persona ha chiesto quanto mancava.
- **Il banco può aggirare il prodotto.** Una garanzia del prodotto non scattava mai sul banco, perché la persona simulata non faceva un passo che la persona vera fa.
- **I casi di verifica finiscono.** Ogni insieme guardato per correggere diventava di taratura; in cinque giorni sono finiti tutti.

Da qui i correttivi della versione 1.8: la prova d'uso per IOC e prima, i due modi dichiarati in `progetto.md` con le loro regole in `due-modi.md`, il criterio di fine per i cicli di miglioramento, le misure non deterministiche (variabilità a codice fermo, traccia prima di correggere, attribuzione solo con la correzione scattata), il banco fedele al prodotto e la scorta dei casi di verifica.

**Il primo progetto, una seconda fase** (11–13 dicembre 2026, metodo 1.8). Dopo IOC il progetto ha aperto due incrementi (un'interfaccia nuova, in modo leggero, e una seconda fase del prodotto), ha portato il secondo al suo LCO e a gran parte del suo LCA, e ha archiviato altre nove change in modo pesante. La sessione di regia non scriveva più a un'esecutrice separata: lanciava gli esecutori come sottoagenti, con ruoli definiti una volta nel progetto, e ne rieseguiva i test.

| Misura | Valore |
| --- | --- |
| Revisioni del criterio prima del codice, nelle change in modo pesante | 7 su 7 hanno corretto il criterio, con 2-11 difetti bloccanti ciascuna |
| Revisioni del criterio prima dell'esecuzione, nelle iterazioni | 4 su 4 hanno corretto il criterio |
| Lettura della revisione di coerenza data a un revisore nuovo, cinque revisioni | 13, 12, 38, 37 e 36 rilievi; 12, 12, 28, 30 e 30 applicati dopo il controllo a campione |
| Deleghe registrate nel diario nell'ultima settimana | circa 25: tutte usate tranne una, corretta; nessuna rifatta; nessuna al livello economico |
| `stato.md` alle ultime sei revisioni | tra 38,5 e 40 KB cinque volte, 46,7 una, senza più voci chiuse da archiviare |
| Criteri dei traguardi di un incremento trovati senza voce da una revisione di coerenza | 3 |
| Voce del diario di una change archiviata | 0,8 KB in media nei primi giorni, 1,7 KB nell'ultima settimana |
| Istanza della persona ripulita da un comando del banco | 1 |
| Fallimenti nati da catene di test eseguite in parallelo, portati alla persona come deroga | 1; sparito con la catena eseguita da sola |

- **La revisione del criterio rende anche nelle change.** Il metodo la chiedeva solo nelle iterazioni. Il progetto l'ha applicata a ogni change in modo pesante: il criterio nel design prima del codice, i test nuovi che falliscono sul codice com'era, l'esito punto per punto nel design archiviato. Nessuna revisione ha lasciato il criterio come l'aveva trovato.
- **Un revisore nuovo legge la coerenza meglio dell'autore.** Il metodo teneva tutta la revisione di coerenza all'agente principale. Dare la lettura a un revisore, tenendo le decisioni, ha triplicato i rilievi.
- **Ruoli scritti una volta.** Quattro sottoagenti del progetto (un revisore, uno che misura, due aree del prodotto) portano i limiti di sempre: git, segreti, riservatezza, spesa, modi, prove. La consegna dice solo il compito, e nessuna delega è stata rifatta.
- **Una soglia diventa un obiettivo.** Senza più nulla di chiuso da archiviare, `stato.md` è rimasto sotto i 40 KB dello script accorciando le voci aperte a quasi ogni iterazione: il posto dove una questione è definita.
- **I traguardi di un incremento nascono senza voci.** Tre volte una revisione di coerenza ha trovato un criterio che nulla avrebbe chiuso, tra cui la prova dall'inizio alla fine; e lo script voleva ogni condizione di successo in una change quando l'incremento non poteva ancora averne.
- **L'istanza della persona non è un banco.** Un comando del banco l'ha ripulita e ricreata; solo allora i comandi hanno imparato a rifiutarla, e le prove sono passate a un'istanza usa e getta.
- **Le esecuzioni in parallelo fanno falsi fallimenti.** Un test è fallito su una porta occupata mentre più catene giravano insieme, ed è diventato una deroga da far accettare alla persona; rieseguito da solo dalla regia, è passato.
- **Una decisione sentita dalla regia è decisa.** Tre decisioni prese dalla persona nella sessione di regia sono state registrate come «riferite» e provvisorie, e corrette lo stesso giorno.
- **Ciò che nessun passo possiede invecchia.** Il file di istruzioni del progetto è stato segnalato non aggiornato da due revisioni di fila e corretto da nessuna; l'inventario di parità non è stato toccato dalle ultime dieci change archiviate, nessuna delle quali riguardava il riferimento; uno schema rigenerato a ogni iterazione portava uno stato che non gli serviva.

Da qui i correttivi della versione 1.9: il criterio scritto e rivisto prima del codice nelle change che toccano garanzie, numeri o dati, limitato a ciò che la change può rompere, con l'esito nel design archiviato e le esecuzioni una dopo l'altra quando condividono una risorsa; la lettura della revisione di coerenza aperta a un revisore; i sottoagenti del progetto; un incremento con le sue voci dall'inizio e il suo IOC, e le sue condizioni di successo accettate dallo script prima che esistano le sue change; l'istanza della persona separata da una usa e getta per le prove; una decisione registrata dalla sessione che la sente; uno stato che accorcia la storia e non le voci aperte, con una soglia che conta solo ciò che si può accorciare (non le voci aperte, le domande aperte e le change non ancora archiviate); voci di diario più brevi; i file d'ingresso riallineati a ogni revisione.

**Il primo progetto, il costo di un'iterazione** (14 dicembre 2026, metodo 1.9). Dopo 108 iterazioni, 92 eventi e 54 change archiviate, i file del metodo erano diventati il costo principale di ogni avvio: ciò che un'iterazione e ognuno dei suoi sottoagenti leggono prima di fare qualunque lavoro.

| Misura | Valore |
| --- | --- |
| `diario.md` | 325 KB in un solo file: lo script di controllo contava le iterazioni solo lì, quindi nulla si poteva spostare |
| Voci del diario | mediana 1,0 KB per un'iterazione e 1,3 KB per un evento; una su dieci oltre 3,4 KB, la più lunga 7,1 KB |
| `stato.md` | 58 KB, di cui 21,5 accorciabili: le righe di 79 voci aperte tengono gran parte del resto |
| `stato-archivio.md` e la specifica | 309 KB e 211 KB |
| La skill letta a ogni avvio (`SKILL.md`, `dopo-lca.md`, `progetto.md`) | 43 KB |
| Consegne delle 236 deleghe di quattro giorni | mediana 2,5 KB, una su dieci oltre 4,7 KB, la più lunga 13,5 KB |
| Cancelli scritti fuori da «Dopo LCA», mai letti dallo script | quelli di 6 voci di un incremento |
| Seme di verifica usato di nuovo con un secondo generatore, non visto dallo script | 1 |
| Change che hanno tenuto ferma una sessione per ore | 2: un test appeso senza tempo massimo, una misura con un modello dentro la change |

- **Un file che cresce soltanto si paga a ogni avvio.** Il diario è in sola aggiunta per scelta, e lo script legava il contatore delle iterazioni a quel solo file. Spostare una voce non è riscriverla: le voci più vecchie vanno in file per mese, byte per byte, e lo script conta su tutti.
- **Una soglia che protegge le voci aperte lascia il file grande.** Dalla 1.9 il testo di una voce aperta non si accorcia per stare sotto una soglia, a ragione; così `stato.md` resta grande quanto il lavoro aperto. La risposta non è una soglia più stretta ma non leggere il file per intero: lo script stampa l'avvio di un'iterazione e le righe che citano un ID.
- **Un archivio non costa nulla solo se nessuno lo legge per intero.** La procedura diceva dove vanno le voci chiuse, non come si rileggono.
- **Una consegna si paga a ogni passo del sottoagente.** I ruoli scritti una volta hanno accorciato le consegne, ma quelle lunghe incollavano testo che il sottoagente poteva aprire da sé.
- **Anche l'attesa è un costo.** Un test senza tempo massimo e una misura lunga dentro una change trasformano un passo piccolo in ore in cui la persona non può correggere la rotta.
- **Lo script controllava meno di quanto diceva la regola.** Il cancello «Prima della change N» era letto solo in «Dopo LCA», e il registro dei semi confrontava un seme di verifica solo con i prototipi precedenti, non con le prove delle change né tra generatori.

Da qui i correttivi della versione 1.10: il diario in file per mese (`archivia-diario.py`, a ogni revisione di coerenza) con i contatori letti su tutti; un tetto di 1500 caratteri per una voce del diario e di 30 KB per `diario.md`, come avvisi; le letture per ID scritte nella procedura, con `controlla.py --contesto` al posto di `stato.md` intero, e gli archivi consultati solo per ID; la consegna breve e la sorveglianza dei sottoagenti in `deleghe.md`; change piccole con un tempo massimo per test e comandi in `dopo-lca.md`; i cancelli controllati in ogni sezione di `stato.md`; un seme di verifica nuovo in tutto il registro, per ogni generatore, con il riuso dichiarato.

Una stima sullo stesso progetto, in byte letti all'avvio di un'iterazione dopo LCA (circa 3,3 byte per token per il Markdown in italiano; le sezioni della specifica, lette per intervallo prima e dopo, restano fuori):

| Letto all'avvio | 1.9 | 1.10 |
| --- | --- | --- |
| La skill (`SKILL.md`, `dopo-lca.md`, `progetto.md`) | 43 KB | 46 KB |
| Stato | 58 KB, `stato.md` intero | 23 KB: `--contesto` (10 KB) e le righe che citano due ID (circa 6,5 KB ciascuno) |
| Le ultime tre voci del diario | 6,5 KB in media, fino a 12 | 4,5 KB al più, quando sono voci scritte sotto il tetto |
| Totale | 108 KB, circa 33 000 token | 74 KB, circa 22 000 token |

Circa un terzo in meno a ogni avvio, e lo stesso per un sottoagente a cui serve lo stato: legge per ID invece di aprire `stato.md` e la coda di un diario di 325 KB. È una stima dalle dimensioni dei file, non una misura delle sessioni: la prossima revisione del progetto dirà se regge.

**Il primo progetto, diciotto giorni misurati** (14 dicembre 2026, metodo 1.10). Dopo 108 iterazioni, 86 prototipi e 54 change archiviate la domanda non era più che cosa aggiungere, ma che cosa il metodo aveva intercettato, quanto era costato e dove aveva sprecato. Contato sul diario, sugli esiti, sui design archiviati, sulla storia di git e, per la prima volta, sulle trascrizioni delle sessioni:

| Misura | Valore |
| --- | --- |
| Giorni, commit, ore di lavoro (intervalli tra commit sotto le due ore) | 18, 329, circa 105 |
| Codice del prodotto e suoi test | 62 700 e 55 700 righe |
| Revisioni del criterio prima dell'esecuzione o prima del codice | 25 (12 nei prototipi, 13 nelle change), tutte con rilievi; almeno 150 difetti bloccanti corretti prima di eseguire qualcosa |
| Verifiche indipendenti | 45; nessuna senza rilievi; 4 hanno cambiato il verdetto, 12 l'esito di un punto o un numero, 6 hanno bocciato la prova e l'hanno fatta correggere |
| Change archiviate senza nessuna delle due, prima della regola della 1.9 | 34 su 53, almeno 11 delle quali su garanzie e dati |
| Difetti trovati dopo che una prova o una change li aveva dati per buoni | 20, dopo 0-17 giorni; in 15 la causa è il banco (troppo piccolo, accanto al percorso del prodotto, senza una persona vera) |
| Change nate per correggerne un'altra | 23 su 72 |
| LCA 1 tornato «no» dopo LCA | 4 volte, una mai scritta nello stato; tre per una prova che ne contraddiceva una precedente |
| Voci aperte e chiuse; voci C aperte | 252 e 174; 47 voci C aperte, sei delle quali dal primo giorno |
| Domande per la persona | 84: 75 decise lo stesso giorno, 7 il giorno dopo; circa 45 come la raccomandazione |
| Revisioni d'impegno | 19, in media una al giorno |
| Richieste al modello; token riletti dalla cache, scritti in cache, in uscita | 66 800; 4,1 miliardi, 87 milioni, 21 milioni |
| Sottoagenti | 266, con il 77% dei token letti: in media 194 richieste e 12 milioni di token letti ciascuno |
| Uscite grezze versionate oltre 500 KB | 12 file, 37 MB, nelle verifiche di due change |
| Oggetto dei commit | 88 caratteri alla mediana, uno su dieci oltre 389, il più lungo 1020 |
| Modelli a pagamento | circa 18 $ dichiarati, su un tetto che la persona ha portato da 20 a 50 $ |

- **La revisione prima di eseguire è ciò che rende di più.** Nessun criterio è uscito com'era entrato, e ciò che corregge non costa ancora nulla: un controllo che non poteva fallire, un oracolo che copiava la regola del codice, un punto costruito perché una parte perdesse.
- **Il revisore a prova fatta cambia di rado il verdetto e trova sempre qualcosa.** Quattro verdetti su 45; il resto sono punti, numeri e portata. Vale il suo costo sulle garanzie (un agente che poteva prendere il nome di sessione di una persona, telefoni che uscivano da colonne numeriche) e poco su una misura di cui ripete solo il conteggio.
- **Tre difetti tardivi su quattro vengono dal banco.** Un banco di sei tabelle contro 1530, un involucro accanto al percorso del prodotto, una persona simulata al posto di una vera. I difetti sono emersi alla prima prova sul percorso del prodotto o alla scala di un cliente vero, fino a diciassette giorni dopo.
- **Una change su tre ne corregge un'altra.** I test di unità archiviavano ogni change; le parti sono state eseguite insieme per la prima volta dalle prove a secco e generali prima di IOC, che hanno trovato cinque difetti di change archiviate fino a cinque giorni prima.
- **Il costo sta nei passi dei sottoagenti.** Un sottoagente rilegge il suo contesto a ogni passo: 194 passi in media. La consegna era già stata accorciata; il numero dei passi non aveva né regola né misura.
- **La persona risponde in fretta, e le si chiede molto.** Nessuna domanda ha aspettato più di un giorno; più di metà sono state decise come la raccomandazione, e una revisione d'impegno è arrivata ogni giorno.
- **La coda del backlog non si prende mai.** Voci C aperte il primo giorno erano ancora aperte, e rilette a ogni avvio.
- **Ciò che nessuno rilegge si versiona e si scrive lo stesso.** Uscite grezze di megabyte in git; oggetti dei commit lunghi come voci di diario, riletti a ogni log di git.

Da qui i correttivi della versione 1.11: un banco sul percorso del prodotto e alla scala del suo primo uso vero, dichiarata in `progetto.md`, oppure un limite di portata; la prova a secco del prodotto prima di archiviare una change che ne tocca il percorso; quanto costa una delega (passi per contesto) in `deleghe.md`, e `costo-sessioni.py` per misurare le sessioni dalle trascrizioni; i difetti trovati dopo e il costo delle sessioni tra le misure della revisione d'impegno; una voce C aperta senza cancello chiusa, rinviata o motivata dopo tre revisioni; le uscite grezze fuori da git, con un avviso dello script di controllo oltre 500 KB; l'oggetto del commit in una riga. Restano alla persona del progetto, perché cambiano il modo in cui i due lavorano insieme: meno revisioni d'impegno, le domande dalla risposta ovvia come avvisi con diritto di veto, una prova d'uso prima di IOC.

**Il primo progetto, dove vanno i token** (14 dicembre 2026, metodo 1.12). L'obiettivo era accorciare il metodo, e la prima misura è stata dove sta il suo costo. Sulle trascrizioni di quattordici giorni (52.700 richieste al modello, 2,9 miliardi di token riletti dalla cache):

| Misura | Valore |
| --- | --- |
| La skill letta all'avvio di un'iterazione dopo LCA (`SKILL.md`, `dopo-lca.md`, `progetto.md`) | 50 KB, circa 14.000 token, in un contesto di 55.000 per richiesta in media |
| Sottoagenti | 220, con il 75% dei token letti |
| Contesto di un sottoagente | 25.000 token al primo passo; 145.000 all'ultimo alla mediana, oltre 306.000 per uno su dieci |
| Passi di un sottoagente | 94 alla mediana, uno su dieci oltre 474, il più lungo 2.564 |
| Deleghe oltre i 200 passi | 61 su 220, con l'83% dei token dei sottoagenti |

- **Il costo non è la prosa.** La skill la legge solo la sessione che la esegue, e i sottoagenti non la leggono: un decimo in meno di `SKILL.md` è ben sotto un centesimo dei token. Riscriverla serve a chi la deve seguire, non al conto.
- **Un file letto a richiesta costa una richiesta.** Ogni richiesta rilegge tutto il contesto. Spostare una sezione in un file suo conviene solo se la maggior parte delle iterazioni non lo apre; altrimenti la richiesta spesa per aprirlo costa più delle righe risparmiate.
- **Una delega lunga paga due volte la sua lunghezza.** Il contesto di un sottoagente cresce a ogni passo e si rilegge a ogni passo. Una delega su quattro ha superato i 200 passi, e quelle hanno preso cinque token su sei.

Da qui i correttivi della versione 1.13: `SKILL.md` riscritta con una regola per punto, tabelle per le regole con più condizioni e un paragrafo per la notazione, più corta di un decimo, con un test che fallisce oltre un tetto; le regole del banco, dei semi e dei modelli nella prova in `banco.md`, letto prima del criterio di una prova che ne ha bisogno; `dopo-lca.md` in sezioni; le letture di un passo lanciate insieme; un limite di passi per ogni delega, un centinaio, e oltre un sottoagente nuovo che parte da una nota scritta; i passi dei sottoagenti tra le misure di `costo-sessioni.py`. Il limite è un'ipotesi: la riga dei passi alla prossima revisione d'impegno dirà se regge.

**Il primo progetto, il limite che la prosa non tiene** (15 dicembre 2026, metodo 1.13). Il limite di passi della 1.13 era una frase nella consegna. Lo stesso giorno tre deleghe l'hanno ricevuta, scritta per esteso, per modificare questo stesso metodo: sono finite dopo 81, 140 e 118 passi. Due su tre hanno superato un limite che avevano letto. Nel primo progetto, nei due giorni precedenti, 21 deleghe oltre i 200 passi avevano preso l'84% dei token dei sottoagenti.

Da qui i correttivi della versione 1.14: il limite di passi imposto dall'harness dove si può (`maxTurns` nella definizione di un sottoagente di Claude Code, `steps` in opencode), messo sopra il limite della consegna, come riparo; un solo ciclo esterno, `modelli/ciclo.sh`, per Claude Code e opencode, una sessione per iterazione, così il contesto di chi dirige riparte vuoto ogni volta; un profilo in `progetto.md` che spegne le regole che al progetto non servono, e `controlla.py --contesto` che nomina le parti della skill da leggere all'avvio, da aprire insieme; le regole per più sessioni in `sessioni.md`; il registro dei semi in un file suo, `semi.md`, consultato per seme e non più letto a ogni avvio; un simbolo, un significato: le colonne del backlog sono `Prob.` e `Imp.`, i tipi d'iterazione hanno codici di tre lettere. I progetti in corso non migrano nulla: lo script di controllo legge il registro vecchio e i nomi di colonna vecchi.

## Origini e parentele

Il metodo non ha un nome proprio in letteratura: è la spirale di Boehm eseguita da un agente, con i registri delle decisioni e la preregistrazione dei criteri, applicata alla specifica invece che al codice.

| Elemento del metodo | Precedente | In comune |
| --- | --- | --- |
| A ogni giro la questione più rischiosa, risolta con un prototipo | modello a spirale di Barry Boehm (1986–88) | il rischio guida il processo; ogni giro lo riduce prima di impegnarsi |
| Traguardi LCO e LCA, revisione d'impegno, condizioni di successo | anchor point e invarianti della spirale (Boehm, 1996–2000); spirale WinWin | traguardi che dicono quando passare oltre; impegno degli stakeholder a ogni giro |
| Esposizione al rischio `Prob. × Imp.` | gestione del rischio software (Boehm, 1991) | priorità calcolate da probabilità e danno |
| Architettura solo dove il rischio lo giustifica | risk-driven architecture, George Fairbanks, *Just Enough Software Architecture* (2010) | lavoro architetturale proporzionato al rischio |
| Prototipi minimi e usa e getta | spike di Extreme Programming (Kent Beck); tracer bullet di *The Pragmatic Programmer* | esperimenti brevi per una domanda tecnica, poi buttati |
| Decisioni D numerate, con il perché | Architecture Decision Records, Michael Nygard (2011) | una decisione per voce, con contesto e motivazione |
| Criterio fissato prima di misurare | preregistrazione nella ricerca scientifica; hypothesis-driven development | l'obiettivo non cambia dopo aver visto i dati |
| Scelte tecniche su prove e fonti primarie | Evidence-Based Software Engineering (Kitchenham, Dybå, Jørgensen, 2004) | prove prima delle opinioni |
| Costruire un artefatto per capire un problema | design science research (Hevner e altri, 2004) | l'artefatto come strumento di conoscenza |

**Parenti recenti, con agenti LLM**

- **Spec-driven development** (GitHub Spec Kit, OpenSpec, Kiro, dal 2025): la specifica versionata guida l'agente prima del codice ([guida 2026](https://levelop.dev/blog/spec-driven-development-complete-guide-2026), [confronto degli strumenti](https://www.augmentcode.com/tools/best-spec-driven-development-tools)). È il parente più vicino per il prodotto, ma la specifica si scrive a tavolino, senza prototipi che ne verifichino le ipotesi. Qui i due si mettono in fila: la spirale decide l'architettura con le prove, OpenSpec ne guida l'implementazione.
- **Autoresearch** di Andrej Karpathy (marzo 2026): un agente modifica, esegue un esperimento a tempo, misura, tiene o scarta, e ripete senza chiedere ([The New Stack](https://thenewstack.io/karpathy-autonomous-experiment-loop/)). È il parente più vicino per il ciclo autonomo, ma ottimizza una sola metrica e produce codice.
- **Agenti scienziati**: i cicli guidati da un solo punteggio imparano a ingannarlo; una difesa proposta è una scheda fissa per ogni esperimento, simile a `ESITO.md` ([arXiv 2608.07542](https://arxiv.org/pdf/2608.07542)).

**Cosa ha di proprio**: la specifica come prodotto verificato dai prototipi; marcatori di evidenza su ogni affermazione; un confine esplicito tra autonomia tecnica e decisioni umane; due sessioni separate, esecuzione e regia; lo studio di un sistema di riferimento con inventari e confronti differenziali.

Autori e date dei precedenti classici sono citati a memoria, senza verifica sulle fonti.
