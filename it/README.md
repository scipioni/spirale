# Spirale: progettare per evidenze

Un metodo per costruire la specifica di un progetto con un agente, verificando ogni scelta prima di scrivere il codice.

[![Spirale: il metodo in una pagina](docs/spirale.svg)](docs/spirale.pdf)

*Il metodo in una pagina: [PDF A4](docs/spirale.pdf) · [SVG](docs/spirale.svg) · con più dettaglio: [PDF A3](docs/spirale-a3.pdf) · [English](../README.md)*

La procedura operativa è una skill per Claude Code, opencode e pi, in `it/.claude/skills/spirale/` (versione italiana; quella inglese è in `.claude/skills/spirale/`). Questa pagina dice che cos'è il metodo e come si avvia; le regole stanno nella skill.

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
  E -- "ogni 5 giri, dopo LCA<br/>alla quinta change archiviata:<br/>revisione d'impegno" --> P2
  P2 -- "rotta confermata<br/>o corretta" --> A
  E -- "LCA: nessuna questione A aperta,<br/>ogni decisione coperta,<br/>prova completa" --> Z(["Specifica pronta<br/>per l'implementazione"])
  Z -- "piano delle change" --> O(["OpenSpec:<br/>change → codice → IOC"])
```

Un agente lavora in ciclo, una questione alla volta. A ogni giro sceglie la questione più rischiosa ancora aperta, la risolve con un'evidenza (un piccolo prototipo, una fonte primaria, lo studio di un sistema di riferimento) e aggiorna la specifica. La persona decide scopo, principi, requisiti e spese; l'agente decide le scelte tecniche. Il ciclo finisce a un traguardo dichiarato, quando la specifica è pronta per l'implementazione.

Il prodotto è **la specifica**, non il codice: i prototipi sono usa e getta e servono solo a decidere.

| Usarlo per | Non usarlo per |
| --- | --- |
| un progetto nuovo con molte incertezze tecniche | piccole modifiche a codice in produzione e coperto da test |
| il rifacimento di un sistema esistente (il «riferimento») | domande di prodotto o di mercato, che nessun prototipo risolve |
| una scelta tra tecnologie da motivare con misure e fonti | una specifica già decisa: lì si parte direttamente da OpenSpec |

## Principi

1. **Evidenze prima delle opinioni.** Ogni affermazione tecnica dice da dove viene: un prototipo, una fonte, oppure che è ancora da verificare.
2. **Il rischio decide l'ordine e la quantità di lavoro.** Un rischio piccolo non merita un prototipo.
3. **Criterio fissato prima di misurare.** Domanda, ipotesi e soglia non si cambiano dopo aver visto i risultati.
4. **Una questione per iterazione, un commit per iterazione.** Il ciclo si può interrompere e riprendere in qualunque momento.
5. **Prototipi minimi e usa e getta.** Ognuno dimostra una sola cosa, con dati sintetici e versioni fissate.
6. **Semplificare vale quanto aggiungere.** Revisioni periodiche tolgono ciò che le evidenze hanno reso superfluo.
7. **Autonomia tecnica, decisioni umane.** Scopo, principi, requisiti, spese e credenziali restano alla persona.
8. **Un esito negativo è un risultato.** «Smentita» e «non concluso» cambiano la specifica quanto «confermata».
9. **C'è un traguardo.** Il ciclo dichiara quando la specifica è pronta e si ferma.
10. **Riservatezza.** Nessun dato reale nel repository; sui sistemi reali solo letture, metadati e conteggi.

## Un'iterazione

Ogni invocazione di `/spirale` esegue una sola iterazione e lascia il repository coerente.

1. **Scelta.** La voce aperta del backlog a rischio più alto; a parità, la più economica da provare.
2. **Criterio.** Domanda, ipotesi e punti numerati con le loro soglie, scritti in `prototipi/NNN-slug/ESITO.md` prima di eseguire.
3. **Lavoro.** Uno di quattro tipi, o una combinazione: inventario del riferimento, ricerca su fonti primarie, prototipo, confronto differenziale con il riferimento.
4. **Verdetto.** Ogni punto riceve sì o no: «confermata», «parziale», «smentita» o «non concluso».
5. **Specifica.** Marcatori, decisioni D e nuove questioni aggiornati; stato, diario, un solo commit. Un'iterazione che non cambia la specifica non ha prodotto nulla.

**Rischio.** Ogni voce porta `RE = Prob. × Imp.`, ciascuno da 1 a 3: la probabilità che l'ipotesi sia falsa e l'impatto sulla specifica se lo è (una riga, una sezione, l'architettura).

| Priorità | Quando | Lavoro |
| --- | --- | --- |
| A | blocca altre voci o un traguardo, oppure `RE ≥ 6` | prototipo o differenziale |
| B | `RE` 3 o 4 | ricerca, prototipo se le fonti non bastano |
| C | `RE ≤ 2` | ricerca o annotazione |

**Che cosa fa valere un'evidenza.**

- Un punto ambiguo vale nella lettura più severa; un criterio reinterpretato dopo i dati porta il verdetto al più a «parziale».
- Taratura e verifica sono separate, per dati, casi ed esaminatore. Un seme di verifica di cui si è letta la misura è consumato.
- Il banco gira sul percorso del prodotto e ne attiva le garanzie; ciò che non attiva è un limite di portata del verdetto.
- Quando la prova pesa, un sottoagente nuovo rivede il criterio prima di eseguire (che cosa lo farebbe passare a torto) e un altro rilegge criterio, codice e output dopo, senza conoscere il verdetto.
- Una misura non deterministica conta solo oltre la variabilità misurata a codice fermo.
- Il lavoro lungo e ben delimitato va a sottoagenti con modelli più economici, con un limite di passi; il giudizio e le revisioni no.

Le regole sono in `banco.md`, `revisioni.md` e `deleghe.md`.

**Marcatori nella specifica.** Chi la apre vede che cosa è provato e che cosa è ancora un'ipotesi.

| Marcatore | Significa |
| --- | --- |
| `[da verificare]` | ipotesi non ancora provata: ha una voce di backlog |
| `[verificato: P-NNN]` | provata da un prototipo, con misure nel suo `ESITO.md` |
| `[documentato: fonte]` | verificata solo su fonti |
| `[provvisorio: in attesa di decisione]` | scelta temporanea su una questione che spetta alla persona |

## Traguardi

Il ciclo genera questioni più in fretta di quanto le chiuda: senza un traguardo non finisce mai.

- **LCO, obiettivi.** Scopo, principi, fuori ambito e **condizioni di successo** numerate (`CS1`, `CS2`…), ognuna con la sua misura, confermati dalla persona.
- **LCA, architettura.** La specifica è pronta per l'implementazione quando:
    1. nessuna questione di priorità A è aperta;
    2. nessun `[da verificare]` architetturale è senza una voce o un rischio accettato;
    3. ogni decisione D è coperta da un prototipo, una fonte o una decisione della persona;
    4. una prova dall'inizio alla fine con il modello di produzione, sul banco dichiarato in `progetto.md`, è «confermata», con un controllo su dati non usati per tarare;
    5. l'ultima revisione d'impegno è confermata.
- **IOC, capacità operativa.** Ogni change del piano archiviata o rinviata; nessuna voce A aperta; la prova dall'inizio alla fine ripetuta sul prodotto con lo stesso banco e la stessa soglia; ogni condizione di successo misurata sul prodotto; se c'è un'interfaccia, una prova d'uso fatta da una persona vera.

Un **rischio accettato** può sostituire un criterio solo quando la persona ha risposto, ed è scritto in `stato.md`.

**Revisione d'impegno.** Ogni cinque iterazioni, e dopo LCA alla quinta change archiviata, l'agente rilegge l'intera specifica, la semplifica e scrive una pagina per la persona: che cosa è cambiato, i cinque rischi principali, le domande in attesa, la proposta per il giro successivo. Il ciclo non si allontana mai più di due revisioni da ciò che la persona ha visto, e il silenzio non conferma nulla.

Una funzione che dopo LCA contraddice un principio o una decisione provata diventa un **incremento**, con i suoi LCO, LCA e IOC.

## Dall'LCA al codice: OpenSpec

A LCA la spirale ha deciso l'architettura, non il comportamento di dettaglio. L'implementazione procede per change con [OpenSpec](https://github.com/Fission-AI/OpenSpec). I due strumenti si passano il lavoro, non si sovrappongono.

| | Spirale | OpenSpec |
| --- | --- | --- |
| Domanda | quale architettura regge? | cosa deve fare questa modifica? |
| Unità | questione Q → evidenza → decisione D | change → specifiche → codice |
| Prova | prototipo usa e getta, `ESITO.md` | scenari verificati dai test del prodotto |
| Scrive | specifica, `stato.md`, diario, `prototipi/` | `openspec/`, codice del prodotto |
| Non tocca | `openspec/` e il codice del prodotto | scopo, principi e decisioni D |

- **Piano delle change.** In `stato.md`: l'elenco ordinato delle change, ognuna con le D e le Q che copre. Ogni D e ogni condizione di successo sta in una change o è rinviata; lo script di controllo dà errore su quelle scoperte.
- **Una change.** La proposta cita le D, i P e le Q che implementa e non li riapre. Una change che tocca una garanzia, un numero o dei dati scrive il suo criterio di accettazione nel design prima del codice, e i test nuovi devono prima fallire sul codice com'era. Il prodotto si scrive dalle specifiche, non si copia da `prototipi/`.
- **Ritorno alla spirale.** Un'incertezza tecnica che cambia ciò che si costruisce diventa una voce Q e un'iterazione, non una scelta fatta a tavolino nel design. Un principio o una D che non regge riapre LCA o apre un incremento. Una scelta di prodotto diventa una domanda U.
- **La prova di un traguardo** ha una change tutta sua, a prodotto fermo; le correzioni vanno in una change che la precede.
- **Due modi.** Il modo pesante protegge garanzie, numeri, dati e sicurezza. Per l'interfaccia e il comportamento di un agente il progetto può dichiarare un modo leggero: modifiche dirette, ciclo breve con la persona, un criterio di fine per ogni ciclo di miglioramento.

Le regole sono in `dopo-lca.md` e `due-modi.md`; `modelli/openspec-config.yaml` le porta dentro ogni artefatto di OpenSpec.

## Chi decide

L'agente non fa domande durante un'iterazione: le scelte di prodotto le registra come domande U, con una raccomandazione, e prosegue con una scelta provvisoria.

| Decide l'agente | Decide la persona |
| --- | --- |
| librerie, versioni, formati, protocolli, configurazioni | scopo, principi, fuori ambito, condizioni di successo |
| struttura dei componenti e dei file | requisiti del riferimento da mantenere o abbandonare |
| rischio e ordine delle voci, verdetti | spese, credenziali, rischi accettati, merge e push |

Il ciclo si ferma a LCA, quando non c'è nulla di aperto, quando una revisione d'impegno aspetta e non si può sostituire, dopo tre iterazioni senza progressi, o quando serve la persona.

Il metodo rende di più con due sessioni: una esegue il ciclo ed è padrona del repository, l'altra fa la regia con la persona e guarda la specifica da fuori (`sessioni.md`).

## I file

Tutto lo stato vive in file versionati: niente resta nella testa dell'agente o in una chat. I percorsi sono quelli predefiniti; ogni progetto dichiara i suoi in `progetto.md`.

| File | Contenuto |
| --- | --- |
| `docs/architettura.md` | la specifica: scopo, principi, architettura, decisioni D, questioni aperte |
| `docs/affinamento/stato.md` | traguardi, backlog (Q), domande per la persona (U), rischi accettati, piano delle change |
| `docs/affinamento/diario.md` | una voce per iterazione o evento, solo in coda; le più vecchie in `diario/AAAA-MM.md` |
| `docs/affinamento/revisioni/R<NN>.md` | revisioni d'impegno |
| `docs/affinamento/riferimento.md`, `parita.md` | dove sta il riferimento e che cosa è permesso; il suo inventario funzionale e come è coperto |
| `docs/affinamento/semi.md`, `prototipi/banco.csv` | il registro dei semi e il banco condiviso, se ci sono |
| `prototipi/NNN-slug/` | codice del prototipo, `ESITO.md`, un comando unico per rieseguire |
| `openspec/` | dopo LCA: le change e le specifiche di comportamento archiviate |
| `.claude/skills/spirale/` | `SKILL.md` e le sue parti, `progetto.md`, `criteri.md`, `modelli/` |
| `HANDOFF.md` | nota di passaggio tra sessioni |

Lo **script di controllo** (`modelli/controlla.py`, solo libreria standard) verifica la parte meccanica prima di ogni commit: contatori e diario, ogni `[da verificare]` con la sua voce, D e Q citate e coperte, esiti completi, semi, dimensioni dei file, piano delle change. Con `--contesto` stampa ciò che serve a un'iterazione per partire, oppure ogni riga che cita un ID, ed esce con 3 quando il ciclo deve fermarsi. I suoi test sono in `tests/test_check.py`.

## Avvio

Il lavoro umano sta quasi tutto all'inizio.

1. Scrivere la specifica iniziale: scopo, principi, architettura di massima, fuori ambito, ogni ipotesi tecnica marcata `[da verificare]`. Scrivere **tutti** i principi che contano e le condizioni di successo: il ciclo ottimizza solo ciò che trova scritto.
2. Copiare la skill e compilare `progetto.md` (profilo, percorsi, riservatezza, modelli, prova dall'inizio alla fine, autonomia dopo LCA) e, se c'è un sistema da replicare, `riferimento.md`.
3. Lanciare una sola iterazione e osservarne una o due, poi avviare il ciclo.
4. Confermare le revisioni d'impegno e rispondere alle domande U; a LCA, rivedere la specifica e fare il merge.
5. Dopo LCA: `openspec init`, compilare `openspec/config.yaml` dal modello, far scrivere il piano delle change e confermarlo.

```sh
# dal proprio progetto, con questo repository clonato accanto
mkdir -p .claude/skills && cp -r ../spirale/it/.claude/skills/spirale .claude/skills/
# facoltativo: il corredo per la nota di passaggio (unire settings.json se esiste già)
cp -rn ../spirale/it/.claude/commands ../spirale/it/.claude/hooks ../spirale/it/.claude/settings.json .claude/
$EDITOR .claude/skills/spirale/progetto.md

git switch -c affinamento
claude            # poi: /spirale           (una iterazione)
sh .claude/skills/spirale/modelli/ciclo.sh   # ciclo autonomo, una sessione per iterazione, fino a STOP
                  #  oppure, in una sessione: /loop /spirale   (poche iterazioni da guardare: il contesto cresce)
mkdir -p .claude/agents && cp ../spirale/it/.claude/skills/spirale/modelli/claude/agents/*.md .claude/agents/   # un sottoagente per livello, con il suo limite di passi

# con opencode invece
mkdir -p .opencode/agents && cp ../spirale/it/.claude/skills/spirale/modelli/opencode/agents/*.md .opencode/agents/
cp -rn ../spirale/it/.opencode/commands ../spirale/it/.opencode/plugins .opencode/   # facoltativo: nota di passaggio
SPIRALE_AGENT=opencode sh .claude/skills/spirale/modelli/ciclo.sh

# con pi invece: la skill copiata sopra, gli agenti di Claude Code e l'estensione (sottoagenti, web, nota di passaggio)
mkdir -p .agents/skills && ln -s ../../.claude/skills/spirale .agents/skills/spirale   # pi non guarda in .claude/skills
mkdir -p .claude/agents && cp ../spirale/it/.claude/skills/spirale/modelli/claude/agents/*.md .claude/agents/
mkdir -p .pi && cp -rn ../spirale/it/.pi/extensions ../spirale/it/.pi/prompts .pi/
ln -s ../.claude/agents .pi/agents          # gli stessi file di agente di Claude Code
pi install npm:@tintinweb/pi-subagents      # esegue i sottoagenti
pi                # dichiarare fidato il progetto, poi: /skill:spirale
SPIRALE_AGENT=pi sh .claude/skills/spirale/modelli/ciclo.sh

python3 .claude/skills/spirale/modelli/controlla.py --contesto       # a che punto è il ciclo, in una pagina
python3 .claude/skills/spirale/modelli/controlla.py --contesto Q12   # ogni riga che cita una voce
python3 .claude/skills/spirale/modelli/controlla.py                  # controllo meccanico
```

**Una sola installazione per tutti i progetti.** La skill può stare fra quelle dell'utente, come link a questo repository: vale in ogni progetto della macchina e si aggiorna con `git pull`, file nuovi compresi. Nel progetto restano solo i suoi file: `progetto.md`, e `criteri.md` se è diverso, accanto a `stato.md`. La skill e lo script di controllo li cercano lì, poi in `.claude/skills/spirale/` del progetto, poi nella skill. Nei comandi qui sopra `.claude/skills/spirale` diventa `~/.claude/skills/spirale`.

```sh
# una volta per macchina
ln -s /percorso/assoluto/spirale/it/.claude/skills/spirale ~/.claude/skills/spirale
# in ogni progetto
mkdir -p docs/affinamento && cp ~/.claude/skills/spirale/progetto.md docs/affinamento/   # poi si compila
```

In Claude Code la skill dell'utente vince su quella con lo stesso nome nel progetto: una copia rimasta lì non viene più usata, tranne i suoi `progetto.md` e `criteri.md`. Un aggiornamento vale subito ovunque: farlo tra un'iterazione e l'altra.

**Aggiornare la copia di un progetto.** Copiare i file nuovi sopra i vecchi tranne `progetto.md`, che è del progetto: confrontarlo con il modello nuovo e prenderne le righe nuove. Lo stesso per `openspec/config.yaml` e per l'intestazione di `stato.md`, copiati dai modelli; poi lanciare lo script di controllo, che avverte se la soglia di revisione scritta lì è quella di una versione precedente. Per pi, dalla 1.19 o da prima, sostituire anche `.pi/extensions/spirale.ts` e i file degli agenti in `.claude/agents/`, aggiungere il collegamento `.pi/agents` e installare il pacchetto, come sopra; Claude Code ignora i campi nuovi dei file degli agenti.

### Esempio: un progetto nuovo

Un progetto inventato: un archivio di fatture scansionate con ricerca. Tre prompt in una sessione normale, poi il ciclo.

```text
Scrivi docs/architettura.md partendo da .claude/skills/spirale/modelli/specifica.md.
Scopo: un archivio di fatture scansionate per un piccolo studio, con ricerca per fornitore, data e testo.
Principi: i dati restano sul server dello studio; deve poterlo gestire una persona sola.
Fuori ambito: contabilità, fatturazione elettronica.
Marca ogni ipotesi tecnica [da verificare] e non scegliere tecnologie che non ho nominato.
Poi chiedimi che cosa manca per scrivere le condizioni di successo.
```

```text
Compila .claude/skills/spirale/progetto.md per questo progetto: nessun riferimento da replicare,
nessun LLM, un'interfaccia utente, prototipi in Python con uv e Podman.
Chiedimi ciò che non puoi sapere: spese, modelli, la prova dall'inizio alla fine.
```

```text
/spirale
```

Il primo `/spirale` inizializza soltanto: ogni `[da verificare]` diventa una voce di backlog con il suo rischio, e le condizioni di successo mancanti tornano come domanda U. Si lancia ancora una o due volte leggendo i commit, poi si avvia il ciclo.

Quando il ciclo si ferma presenta le domande U e la revisione d'impegno. Si risponde a parole, e si orienta il lavoro con un'iterazione mirata quando si vuole una questione per prima:

```text
U2: sì, come raccomandi. U4: no, il riconoscimento del testo deve funzionare senza rete: registralo come principio.
Confermo la revisione R01.
```

```text
/spirale quanto impiega il riconoscimento del testo su 10.000 pagine su questa macchina?
```

### Esempio: un progetto esistente

Il codice c'è già e una nuova attività porta un'incertezza tecnica. Un caso inventato: un'applicazione web in produzione, a cui va aggiunta l'esportazione in Excel di report da 500.000 righe. La specifica copre la nuova attività, non tutto il prodotto:

```text
Scrivi docs/architettura.md partendo da .claude/skills/spirale/modelli/specifica.md.
Scopo: esportazione in Excel di report fino a 500.000 righe.
Descrivi l'architettura esistente solo dove l'esportazione la tocca, leggendo il codice,
e marca quelle affermazioni [documentato: percorso del file]. Ogni scelta della parte nuova è [da verificare].
Principi: nessun nuovo servizio da gestire; l'esportazione non deve rallentare le pagine interattive.
```

Poi `progetto.md` come sopra, con «Riferimento da replicare: no» (il codice esistente è il posto dove la funzione arriva, non un sistema da replicare), e `/spirale` per inizializzare. Da lì ogni nuova attività è uno di tre prompt:

| L'attività | Prompt |
| --- | --- |
| ha una domanda tecnica | `/spirale l'esportazione può girare nel processo web entro 512 MB?` |
| è un requisito nuovo, dopo LCA | `Nuovo requisito: l'esportazione anche in PDF. Registralo come voce e di' quali principi e decisioni tocca.` |
| non ha incertezze tecniche | nessuno per la spirale: direttamente una change di OpenSpec |

Con il primo la skill aggiunge la voce al backlog e la risolve in quell'iterazione. Con il secondo mette la voce in «Dopo LCA», oppure apre un incremento se il requisito contraddice un principio o una decisione provata.

**Il corredo per la nota di passaggio** è indipendente dalla skill. `/handoff` aggiorna `HANDOFF.md`, una nota breve che dice dove si è interrotto il lavoro; un hook SessionStart (`.claude/hooks/handoff-start.sh`, richiede `jq`) la carica a ogni avvio di sessione, con lo stato di git. Per opencode lo stesso comando e un plugin sono in `.opencode/`; per pi lo stesso comando è in `.pi/prompts/` e l'estensione in `.pi/extensions/` carica la nota con lo stesso script.

## Che cosa hanno insegnato i primi progetti

Il metodo è stato usato su tre progetti. Il primo è andato dalla specifica al prodotto in diciotto giorni: 108 iterazioni, 86 prototipi, 54 change archiviate. Quando un progetto chiude un traguardo, le sue proposte per il metodo tornano qui con le loro evidenze e, se reggono, entrano nella skill in entrambe le lingue. La skill porta in testa la sua versione (ora 1.22).

| Osservato | Correttivo | Versione |
| --- | --- | --- |
| Un principio non scritto viene violato; il backlog è passato da 19 a 58 questioni in un giorno; la persona non segue cinquanta iterazioni | condizioni di successo, traguardi, priorità per rischio, revisioni d'impegno | prima della 1.2 |
| Controlli sui dati usati per tarare; «parziale» come verdetto di comodo; `stato.md` che cresce soltanto | criterio a punti, taratura separata dalla verifica, revisore avversario, archivio dello stato, script di controllo | 1.2 |
| Dopo LCA nessuno teneva il ritmo: nove change senza una revisione, una revisione confermata con venti ore di ritardo | revisione legata al conto delle change archiviate, banco della prova dichiarato, condizioni di successo misurate | 1.3 |
| Il revisore arriva a prova fatta; l'ultima change raccoglie tutto | revisione del criterio prima della prova, portata del verdetto, registro dei semi, una change per la sola prova | 1.4 |
| IOC raggiunto, poi la prima prova d'uso ha smentito l'interfaccia; stesso codice, da 3 a 6 casi su 6 | prova d'uso, due modi, criterio di fine per i cicli di miglioramento, regole per le misure non deterministiche | 1.8 |
| Le revisioni del criterio lo hanno corretto ogni volta; un revisore nuovo ha triplicato i rilievi di una revisione di coerenza | criterio prima del codice nelle change, lettura di coerenza aperta a un revisore, sottoagenti del progetto | 1.9 |
| I file del metodo erano il costo principale di ogni avvio | diario in file mensili, lettura per ID con `--contesto`, deleghe brevi, limiti di tempo | 1.10 |
| Tre difetti tardivi su quattro venivano dal banco; una change su tre ne correggeva un'altra | banco sul percorso del prodotto e alla sua scala, prova a secco prima di archiviare, `costo-sessioni.py` | 1.11 |
| I sottoagenti leggevano tre quarti dei token; un limite di passi scritto nella delega è stato superato da due deleghe su tre | limite di passi per delega, imposto dall'harness; una sessione per iterazione | 1.13, 1.14 |
| Dopo LCA il ritmo lo davano revisioni, verifiche e consolidamenti di residui estetici più delle funzioni nuove (decisione della persona di ridurre i tempi di sviluppo) | revisione di coerenza ogni cinque change archiviate, rifiniture in un blocco alla fine dell'incremento, fino a tre change in parallelo in worktree, revisione del criterio e verifica indipendente solo dove obbligatorie, test proporzionati | 1.16 |
| Difetti piccoli e chiari confermati con prove col modello, misure sul banco e campagne di mutanti che la lettura del codice rendeva inutili (osservazione della persona) | un difetto chiaro e circoscritto si corregge subito con uno o due test mirati; prove col modello e misure solo per i traguardi e gli effetti che il codice non mostra | 1.17 |
| 12 prove su 28 finite `non concluso`, circa otto per il banco, i controlli o la macchina occupata: la revisione leggeva il criterio, nessuno provava il banco | prova pilota del banco su dati a perdere, prima di fissare il criterio | 1.18 |
| Tre fork di una sessione lunga sono partiti da circa 180 mila token ciascuno, contro i 23 mila di un sottoagente nuovo; il limite di passi nella consegna è stato superato almeno tre volte; la sessione principale ha letto l'83% dei token dell'affinamento | una sezione su come implementare una change con sottoagenti nuovi, agenti pronti con `maxTurns`, un livello per chi scrive il codice, una sessione nuova per iterazione e per change come modo predefinito | 1.18 |
| Una misura di quattro ore messa dentro una change; le verifiche indipendenti di due change hanno trovato, eseguendo il codice, quattro difetti bloccanti sfuggiti ai test | misure lunghe in una coda fuori dalle change, la verifica prima delle misure, un revisore che prova a rompere il codice | 1.18 |
| Dopo un aggiornamento della skill `stato.md` riportava ancora la soglia di revisione della versione vecchia | lo script di controllo confronta la soglia scritta nel progetto con la sua; come aggiornare la copia | 1.18 |
| Su pi la skill non compariva nemmeno, e l'harness non aveva sottoagenti, strumenti web né ciclo | supporto per pi: link, estensione con `maxTurns` imposto, ciclo, costo delle sessioni | 1.19 |
| Su pi un sottoagente in corso mostrava solo il numero di passi e l'ultimo testo, senza modo di aprirlo o guidarlo | l'estensione fa girare i sottoagenti in `@tintinweb/pi-subagents`; gli stessi file di agente servono Claude Code e pi | 1.20 |
| Una change lunga: sottoagenti di 25 minuti con container e immagini, prove a secco di 45 minuti a ogni parte, la suite intera prima del push (osservazione della persona); due change parallele, ognuna verde, hanno rotto insieme un elenco chiuso; un controllo in una pipe non ha fermato un commit; un riavvio ha lasciato oggetti git vuoti; lo squash ha cancellato l'ordine che provava il congelamento di un seme | nei sottoagenti solo test mirati, una prova d'insieme alla fine fatta dall'orchestratore, una change piccola senza sottoagenti; rebase come primo passo nel worktree, test d'inventario dopo la seconda integrazione, pulizia di worktree e rami; esito del controllo letto, non il codice della pipe; `sync` e riparazione del repository; squash per filone con l'elenco dei commit originali; revisore in sola lettura con patch; formattatore nel suo perimetro; la prova aggiornata con la change che cambia identità o permessi di un percorso | 1.21 |
| Un banco di casi reali con sessioni dell'agente di circa cinquanta minuti: un giro dopo ogni correzione, uno perso per una sorgente remota caduta a metà (la persona: arrivare agli obiettivi in meno tempo) | un giro per gruppo di correzioni, trovate leggendo l'ultima traccia; la correzione provata prima sui dati veri senza modello; una sonda di connessione alle sorgenti prima del giro; nulla lasciato acceso | 1.22 |

Che cosa hanno misurato i diciotto giorni:

- 25 revisioni del criterio prima della prova o del codice, tutte con rilievi: almeno 150 difetti bloccanti corretti prima di eseguire qualcosa.
- 45 verifiche indipendenti dopo la prova, nessuna senza rilievi; 4 hanno cambiato il verdetto.
- 20 difetti trovati dopo che una prova o una change li aveva lasciati passare, 15 causati dal banco.
- 23 change su 72 nate per correggerne un'altra.
- 84 domande per la persona, 75 decise lo stesso giorno.

Sono conteggi su un solo progetto, non un confronto con un altro metodo. Il resoconto completo di ogni fase è nella storia di questo file (`git log -p it/README.md`).

## Origini

Il metodo è la spirale di Boehm (1986–88) eseguita da un agente, applicata alla specifica invece che al codice. Prende da Boehm i traguardi LCO e LCA e l'esposizione al rischio, dagli spike di Extreme Programming i prototipi usa e getta, dagli Architecture Decision Records (Nygard, 2011) le decisioni numerate, e dalla preregistrazione nella ricerca scientifica il criterio fissato prima. Autori e date sono citati a memoria.

I parenti recenti più vicini sono lo spec-driven development (Spec Kit, OpenSpec, Kiro), dove la specifica si scrive a tavolino senza prototipi che la sostengano, e l'autoresearch di Karpathy (2026), un ciclo autonomo di esperimenti che ottimizza una sola metrica e produce codice.

Che cosa ha di proprio: la specifica come prodotto verificato dai prototipi, marcatori di evidenza su ogni affermazione, un confine esplicito tra autonomia tecnica e decisioni umane, due sessioni separate, e lo studio di un sistema di riferimento con inventari e confronti differenziali.
