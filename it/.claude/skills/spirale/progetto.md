# Progetto: <nome>

Ciò che la skill `spirale` deve sapere di questo progetto. È l'unico file da
compilare quando si porta la skill in un progetto nuovo (insieme a
`criteri.md`, se i criteri di scelta tecnologica sono diversi). Se la skill è
fra quelle dell'utente, copialo accanto a `stato.md` e compila la copia.
Sostituisci ogni `<…>` e togli le sezioni che non servono.

## Profilo

Che cosa ha questo progetto. Una riga «no» spegne le regole di quella
caratteristica; senza questa sezione valgono tutte, quindi un progetto che
usa già la skill non deve aggiungerla. Lo script di controllo la legge per
dire quali parti della skill leggere all'avvio: senza, `due-modi.md` e
`sessioni.md` si leggono a ogni avvio, quindi aggiungerla conviene.

| Caratteristica | sì/no |
|---|---|
| Riferimento da replicare | <sì/no> |
| LLM nel prodotto o nelle prove | <sì/no> |
| Banco generato da semi | <sì/no> |
| Più sessioni sullo stesso repository | <sì/no> |
| Due modi di lavoro | <sì/no> |
| Interfaccia utente | <sì/no> |

## Percorsi

| Cosa | Dove |
|---|---|
| Specifica | `docs/architettura.md` |
| Riferimento, stato e suo archivio, diario (con i file per mese in `diario/`), parità | `docs/affinamento/` |
| Revisioni d'impegno | `docs/affinamento/revisioni/` |
| Registro dei semi, se il banco è generato da un seme (modello in `modelli/semi.md`): si consulta per seme o per prova, non si legge all'avvio | `docs/affinamento/semi.md` |
| Prototipi | `prototipi/NNN-slug/` |
| Banco di riferimento: dati di più prototipi, CSV o JSON con la colonna taratura o verifica; per un banco generato, il comando che lo genera e i semi di taratura e di verifica; un dato, non codice | `<prototipi/banco.csv>`, se c'è |
| Implementazione dopo LCA (OpenSpec) | `openspec/`, configurato da `modelli/openspec-config.yaml` |
| Nota di passaggio | `HANDOFF.md` |

Ramo di lavoro: `affinamento`, da `main`. Nessun push se non lo chiede
l'utente.

## Sezioni della specifica

Dove stanno, nella specifica, le parti che la skill nomina.

| Ruolo | Sezione |
|---|---|
| Scopo | <§0> |
| Principi | <§1> |
| Architettura (criterio LCA 2) | <§3–§9> |
| Registro delle decisioni | <§10> |
| Questioni aperte | <§11> |
| Fuori ambito | <§12> |

## Riferimento e riservatezza

<Se c'è un sistema da replicare: qual è e dove sta la sua descrizione
(`docs/affinamento/riferimento.md`). Altrimenti togli la sezione.>

- <Nomi anonimi da usare nei file versionati e nei messaggi di commit per
  clienti, istanze e host; i nomi reali restano fuori dal repository.>
- <Cosa si replica: le funzioni, non il codice.>

## Prova dall'inizio alla fine (criterio LCA 4)

<Che cosa deve riuscire, da capo a fondo e con il modello di produzione,
perché l'architettura si possa dire dimostrata. Esempio: «dalla sorgente al
risultato finale, corretto contro i valori attesi, passando per approvazione
ed esecuzione in produzione». Dichiara anche:>

- <Banco: quale, e quali classi di errore note copre con i suoi casi.>
- <Ripetizioni per modello, e modello o modelli di produzione.>
- <Soglia di ammissione, scritta qui o nel primo ESITO.md della prova.>
- <Taratura e verifica: quali dati, o quali semi se il banco è generato,
  servono a stimare e quali a controllare; un seme di verifica non serve mai
  a tarare. Indica anche quale prova reale fa le veci della verifica, se c'è.>
- <Garanzie del prodotto che il banco attiva (controlli, contratti,
  permessi) e quelle che non attiva: una non attivata è un limite di portata.>
- <Scorta dei casi di verifica: dove sta, quanti casi mai usati restano,
  quando si reintegra.>
- <Scala del primo uso vero (tabelle, righe, file, persone) e scala del
  banco: un ordine di grandezza in meno è un limite di portata.>
- <Prova a secco del prodotto dall'inizio alla fine senza modelli a
  pagamento, se c'è, e il suo comando: una change che ne tocca il percorso
  la supera prima di essere archiviata.>

<Un banco più piccolo di quello di una condizione di successo è un rischio
accettato da registrare in stato.md.>

## Stakeholder per le condizioni di successo

<Chi deve poter dire che il progetto è riuscito: chi lo usa, il cliente
finale, chi lo vende, chi lo gestisce… Se il profilo dichiara un'interfaccia
utente, chi la usa ha almeno una condizione di successo d'uso.>

## Ambiente dei prototipi

- <Linguaggio e strumenti. Esempio: Python con `uv`, script singoli con
  dipendenze inline (PEP 723) eseguiti con `uv run`.>
- <Container: Podman o Docker, come avviarli e come spegnerli a fine
  iterazione. Particolarità della macchina.>

## Modelli LLM autorizzati

Le autorizzazioni valgono come registrate in `stato.md`; qui c'è il modo d'uso.

- **A pagamento**: <modello, tetto di spesa per iterazione, come il codice lo
  impone, da dove si legge la chiave senza stamparla>. Togli la voce se non ce
  ne sono.
- **Locale**: <modello ed endpoint>. Utile anche come revisore di un'altra
  famiglia nella verifica indipendente.

## Harness

<Quale agente esegue la skill, e come fa ciò che la skill chiede senza
nominare uno strumento: fermare il ciclo, gli strumenti web, i sottoagenti e
il loro modello, il corredo della nota di passaggio, il costo delle sessioni.
Tieni il blocco del tuo harness e cancella gli altri.>

**Claude Code**

- Ciclo, una sessione per iterazione, il modo predefinito: `modelli/ciclo.sh` (`claude -p`),
  ognuna da un contesto vuoto, finché `controlla.py --contesto` esce con 3
  o un'iterazione chiude con una riga `STOP: <motivo>`. Per fermarti,
  chiudi la risposta con quella riga.
- Ciclo in una sessione sola, solo per due o tre iterazioni da guardare:
  `/loop /spirale`, fermato con `ScheduleWakeup` e `stop: true`. Il contesto
  cresce a ogni iterazione e si rilegge a ogni richiesta: in un progetto la
  sessione principale ha letto l'83% dei token dell'affinamento. Anche a
  mano, una sessione nuova (o `/clear`) per ogni iterazione e per ogni
  change: lo stato sta nei file.
- Web: `WebSearch` e `WebFetch`, caricati con ToolSearch se sono differiti.
- Sottoagenti: lo strumento Agent, `Explore` per leggere codice,
  `general-purpose` per le ricerche; il modello nel suo parametro `model`
  (livelli in «Modelli per compito»); un agente per livello in
  `.claude/agents/` (modelli in `modelli/claude/agents/`), con il limite di
  passi nel prompt e `maxTurns` sopra quello come riparo imposto
  dall'harness; anche i sottoagenti del progetto vanno lì, con gli stessi
  due limiti. Per gli agenti predefiniti il limite di passi sta solo nella
  consegna, e nulla lo impone. Al limite lo strumento propone di riprendere
  l'agente con `SendMessage`, che gli ridà il limite intero: lanciane invece
  uno nuovo dalla sua nota o dal diff. Non un fork della sessione
  (`deleghe.md`).
- Nota di passaggio: `.claude/commands/handoff.md` e l'hook SessionStart
  `.claude/hooks/handoff-start.sh` collegato in `.claude/settings.json`.
- Costo delle sessioni: `modelli/costo-sessioni.py` (trascrizioni in
  `~/.claude/projects/`).

**opencode**

- Ciclo: opencode non ne ha uno; `SPIRALE_AGENT=opencode modelli/ciclo.sh`
  esegue un'iterazione per sessione (`opencode run`) finché `controlla.py --contesto`
  esce con 3 o un'iterazione chiude con una riga `STOP: <motivo>`. Per
  fermarti, chiudi la risposta con quella riga.
- Web: `webfetch`, e uno strumento di ricerca se un plugin lo fornisce;
  sempre caricati.
- Sottoagenti: lo strumento `task` (`subagent` nel motore V2), `explore`
  per leggere codice, `general` per le ricerche. Un livello è un agente
  definito una volta in `.opencode/agents/` (modelli in
  `modelli/opencode/agents/`) con il suo `model` e i suoi `steps`: il
  livello si sceglie nominando l'agente. Il limite di passi è scritto nel
  prompt dell'agente, e `steps` è il riparo imposto dall'harness. Anche i sottoagenti del progetto vanno in `.opencode/agents/`.
- Nota di passaggio: `.opencode/commands/handoff.md` e il plugin
  `.opencode/plugins/handoff-start.ts`, che esegue lo stesso script dell'hook.
- Costo delle sessioni: `modelli/costo-sessioni.py --opencode`.

**pi**

- pi non cerca le skill in `.claude/skills/`: trova questa dal link
  `.agents/skills/spirale`. A mano: `/skill:spirale [questione]`, in una
  sessione nuova (`/new`) per ogni iterazione.
- Ciclo: pi non ne ha uno; `SPIRALE_AGENT=pi modelli/ciclo.sh` esegue
  un'iterazione per sessione (`pi -p`) finché `controlla.py --contesto` esce
  con 3 o un'iterazione chiude con una riga `STOP: <motivo>`. Per fermarti,
  chiudi la risposta con quella riga. pi non chiede permessi: i limiti sono
  quelli dell'utente con cui gira.
- Il resto viene dall'estensione `.pi/extensions/spirale.ts`, caricata
  quando il progetto è dichiarato fidato.
- Web: `web_search` (con il comando `claude`, sul suo abbonamento) e
  `web_fetch`; sempre caricati.
- Sottoagenti: lo strumento `subagent` (`agent`, `prompt`) dell'estensione,
  che li fa girare in `@tintinweb/pi-subagents` (`pi install
  npm:@tintinweb/pi-subagents`) e ne aspetta la fine. Per le deleghe della
  spirale si usa questo, non lo strumento `Agent` del pacchetto. Gli agenti
  sono in `.pi/agents`, collegamento a `.claude/agents` (modelli in
  `modelli/claude/agents/`): il livello si sceglie nominando l'agente.
  `model` è un nome come `sonnet`, cercato nel provider della sessione e poi
  in `claude-code`, o un `provider/id` intero; il limite di passi è nel
  prompt dell'agente, e `max_turns` è il riparo imposto dal pacchetto (più
  5 passi al massimo per chiudere); Claude Code legge `maxTurns` nello stesso
  file: i due restano uguali. Più chiamate in un messaggio vanno in
  parallelo; un sottoagente parte sempre vuoto, non si riprende e non ne
  lancia altri. `/agents` li mostra dal vivo.
- Nota di passaggio: `.pi/prompts/handoff.md`; l'estensione carica la nota
  con lo script dell'hook, `.claude/hooks/handoff-start.sh`.
- Costo delle sessioni: `modelli/costo-sessioni.py --pi`.

## Modelli per compito

<Facoltativa. Quale modello fa i lavori che la skill può delegare («Deleghe e
livelli di modello»). Senza questa sezione ogni sottoagente usa il modello
della sessione. Si parte prudenti e si abbassa un livello quando le revisioni
d'impegno mostrano che le deleghe reggono.>

| Livello | Modello (come si passa: «Harness») |
|---|---|
| economico | <haiku> |
| intermedio | <sonnet> |
| principale | quello della sessione |

| Compito | Livello |
|---|---|
| Inventario: lettura del riferimento | <economico> |
| Ricerca su internet | <intermedio> |
| Prototipo: scrittura ed esecuzione, a criterio scritto | <intermedio> |
| Change: codice e test di un gruppo di task, a specifiche e design scritti | <principale; intermedio per i gruppi che non toccano garanzie, quando le revisioni mostrano che le deleghe reggono> |
| Revisione del criterio, verifica indipendente, lettura della revisione di coerenza | principale; mai inferiore |

<Sottoagenti del progetto, se ci sono (nella cartella degli agenti
dell'harness): nome, ruolo, livello. I loro limiti di sempre sono scritti lì una volta (`deleghe.md`).>

## Modi di lavoro

<Facoltativa. Se il progetto usa i due modi (`due-modi.md`): le aree del modo
pesante e di quello leggero, l'elenco vivo dei difetti, l'istanza su cui la
persona prova. Togli la sezione, e metti «no» nel profilo, se tutto il lavoro
segue il modo pesante.>

- Modo pesante: <aree, per esempio garanzie, numeri, dati, sicurezza>
- Modo leggero: <aree, per esempio interfaccia, esperienza d'uso, agente>
- Elenco vivo dei difetti: <`docs/esperienza.md`>
- Istanza per la persona: <dove sta, come si rigenera>
- Istanza usa e getta per prove automatiche e misure: <come si crea e si
  toglie; quella della persona non si usa mai per queste>

## Autonomia dopo LCA

<Fin dove arriva l'agente senza chiedere, una volta raggiunto LCA: solo il
piano delle change; piano e implementazione; fino alla pubblicazione. Se può
committare e pushare, e con quale tetto di spesa. Se manca, solo il piano.>

## Script di controllo

Controlla la parte meccanica di stato, diario, specifica, `ESITO.md` e, dopo
LCA, del piano delle change; uscita 1 sugli errori. Si lancia dalla radice
del progetto, con i percorsi di questa pagina:

`python3 ~/.claude/skills/spirale/modelli/controlla.py`

(`.claude/skills/spirale/…` se la skill è copiata nel progetto).

Con `--contesto [ID …]` non esegue controlli e stampa ciò che serve per
cominciare un'iterazione, o dove sono citati gli ID dati, con `file:riga`.
Accanto, `archivia-diario.py` sposta le voci più vecchie del diario in
`diario/AAAA-MM.md` (stessi `--radice` e `--affinamento`; `--tieni N`,
`--prova`), e `costo-sessioni.py` somma i token delle sessioni dalle
trascrizioni dell'harness (`--dal AAAA-MM-GG`), per la revisione d'impegno.

<Se i percorsi sono diversi: `--specifica`, `--affinamento`, `--prototipi`,
`--progetto`. Se il progetto è nato con modelli più vecchi: `--prototipi-da N`,
con N il primo prototipo scritto con i modelli attuali, e `--diario-da
AAAA-MM-GG`, con la data della prima voce del diario nel formato attuale, e
`--tetto-da AAAA-MM-GG`, con la data da cui conta il tetto sulla lunghezza
di una voce (se manca, da `--diario-da`).>

## Passi di chiusura aggiuntivi

<Ciò che va fatto a ogni iterazione prima del commit oltre a stato e diario:
rigenerare uno schema, aggiornare un indice… Un passo scritto qui si paga a
ogni iterazione: un documento derivato che non porta stato, piano né
questioni aperte si rigenera solo quando cambia ciò che mostra. Togli la
sezione se non serve.>
