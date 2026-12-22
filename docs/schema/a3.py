"""The richer schema of the method on one A3 landscape page (PDF only), in
English and Italian. It is laid out in HTML and printed by chromium; version
and date are those of the A4 schema and are passed in by build.py, which calls
render() for each language."""
import html, json, math, os, pathlib, re, subprocess

PW, PH = 1587, 1122            # A3 landscape at 96 dpi
PAD_X, PAD_Y = 34, 16
CW = PW - 2 * PAD_X            # content width
P1W, P2X, BAND = 664, 760, 390  # phase panels: width of the first, left edge of the second, height
COLUMNS = [[0, 1], [3, 5], [4, 2], [6, 7, 8]]   # the cards of each column, by their index in T[lang]["cards"]
REPO = "github.com/scipioni/spirale"
INK, MUTE, RULE = "#111827", "#6b7280", "#e5e7eb"
VIOLET, AMBER, TEAL = "#6d28d9", "#b45309", "#0f766e"

T = {
 "en": dict(
  out="docs/spirale-a3", title="Spirale", tag="evidence-driven design",
  sub="Before any code is written, an agent verifies the technical choices one at a time, with evidence. Once the specification is ready, the code is written change by change with OpenSpec. The product of the spiral is **the specification**: prototypes are throwaway and exist only to decide.",
  use=("Use it for", "a new project with many technical uncertainties · the rebuild of an existing system (the “reference”) · a choice between technologies to justify with measurements"),
  nouse=("Not for", "small changes to tested code in production · product or market questions · a specification already decided: start from OpenSpec"),
  p1=dict(label="PHASE 1 · SPECIFICATION", title="The spiral: deciding the architecture with evidence",
          facts=["**Question** which architecture holds?   **Proof** a throwaway prototype, `OUTCOME.md`   **Unit** question Q → evidence → decision D",
                 "**Writes** specification, state, journal, prototypes   **Does not touch** `openspec/`, product code   **One turn** = one iteration = one commit"]),
  steps=[("1 · Choose", "Read `project.md`, then state and journal by ID. Take the open question (Q) with the highest risk (**RE**); among equals, the cheapest to test. Every 5 turns: a coherence review."),
         ("2 · Fix the criterion", "Question, hypothesis and numbered points with their thresholds, in `OUTCOME.md` before the run and never changed. Calibration data apart from validation data. For a milestone, a fresh subagent reviews the criterion first."),
         ("3 · Gather evidence", "An inventory of the reference, research on primary sources, a minimal prototype, or a differential against the old system. Synthetic data, pinned versions, one command to rerun, at most three approaches."),
         ("4 · Judge and update", "Each point yes or no: confirmed only if all are. Independent check when the verdict matters, and its scope. Markers, decision (D) and new questions in the specification; then state, journal, check script and **one commit**.")],
  start="draft 1", lca="LCA", lca_sub=["spec", "ready"], back="back",
  legend=[("start", "draft 1: hypotheses marked `[to verify]`"), ("lco", "LCO milestone"),
          ("rev", "commitment review: every 5 turns, or 5 changes after LCA, the person confirms")],
  stop=("The loop stops when", "LCA is reached · no entry is open · a review is due and the previous one is still pending · three turns in a row bring no progress · the person is needed. Then the agent rewrites `HANDOFF.md`."),
  p2=dict(label="PHASE 2 · IMPLEMENTATION", title="OpenSpec: building the product, one change at a time",
          facts=["**Question** what must this change do?   **Proof** scenarios checked by the product's tests   **Unit** change → specs → code",
                 "**Writes** `openspec/`, product code   **Does not touch** scope, principles, decisions D"]),
  chain=["plan", "proposal", "specs", "design", "code", "archive"], each="for every change in the plan",
  rows=[("Plan", "ordered list of changes in `state.md`: each row says which D, Q and success conditions it covers; a D that no change covers is architecture that will not be built. Kept coherent at every review and before each proposal; the person confirms it. The agent's autonomy after LCA is set in `project.md`."),
        ("Proposal", "cites the D, P and Q it implements and its row in the plan; does not reopen proven choices; lists the U questions it leaves open and the provisional choices it adopts"),
        ("Specs", "requirements and scenarios a test can check: they describe a behavior, they do not choose the architecture"),
        ("Design", "takes the choices from the specification and the `OUTCOME.md` files, cited; a choice that binds other changes becomes a D row; a C entry may close here, a B entry only with evidence; on guarantees, numbers or data: criterion here before the code, reviewed for milestones, A entries or impact 3"),
        ("Code", "written from the specs, not copied from prototypes: prototypes are evidence, not foundations"),
        ("Archive", "every cited D is compared with the code and corrected where they differ; unfinished tasks are completed or handed to a named change; closed entries move to `state-archive.md`; the counter of archived changes grows by one; an event in the journal")],
  blocks=[
   ("Back to the spiral: a change stops on", "ret",
    [("a technical doubt the design cannot settle", "a Q entry and one turn of `/spirale`"),
     ("a principle P or a decision D that does not hold", "LCA reopened, or a new increment"),
     ("a product choice", "a U question for the person")]),
   ("The change of the run", "p",
    "A milestone's run has its own change, holding only the run: bench, criterion, measures. Fixes go in a consolidation change before it; the criterion is written with the product frozen. If the run fails, the fix is another change and the run is repeated on new validation data."),
   ("Pace and events after LCA", "p",
    "A counter in `state.md` counts changes archived since the last coherence review: warning at the fifth, error from the sixth. Work outside a turn leaves an **event** in the journal. Interface and agent can follow a **light mode**, with an exit criterion (`two-modes.md`)."),
  ],
  miles=[
   ("LCO", "Life Cycle Objectives", "", "p",
    "Objectives agreed: scope, principles, out of scope and **success conditions** confirmed by the person. Success conditions are numbered (CS1, CS2…) and carry their measure: at LCA each one has a test, a bench or a run P-NNN, or else an accepted risk. If the product has an interface, at least one is about its use."),
   ("LCA", "Life Cycle Architecture", "Ready for code, when all hold", "ol",
    ["no open question of priority A",
     "no architectural `[to verify]` without a Q entry or an accepted risk",
     "every decision D backed by a prototype, a source or a decision of the person",
     "an end-to-end run with the production model on the bench declared in `project.md`, confirmed with full scope and checked on data not used for calibration, or accepted risks",
     "the latest commitment review confirmed"]),
   ("IOC", "Initial Operational Capability", "Product working", "ul",
    ["every change in the plan archived, or deferred by the person",
     "no open question of priority A, or an accepted risk",
     "the end-to-end run of LCA 4 repeated on the product, same bench and same threshold",
     "every success condition measured on the product (a usage test too), or an accepted risk",
     "the person's confirmation"]),
   ("+", "After LCA", "Entries, accepted risks, increments", "ul",
    ["**New entry**: it states which P, D or P-NNN it touches. If it contradicts none it goes in “After LCA” and does not block; A and B entries name the change before which they must close. If it contradicts one: LCA reopened, or an increment.",
     "**Increment**: a feature that changes principles or proven decisions, with its own LCO, LCA and IOC, same criteria, same loop; every criterion has its entry from the start.",
     "**Accepted risk**: a row in `state.md`, written only after the person has answered."]),
  ],
  cards=[
   ("Ten principles", VIOLET, None, "ol",
    ["**Evidence before opinions**: every statement says where it comes from.",
     "**Risk decides** the order and the amount of work.",
     "**Criterion fixed before measuring**, never changed afterwards.",
     "**One question, one commit per turn**: the loop can stop and resume.",
     "**Minimal, throwaway prototypes**: each proves one thing.",
     "**Simplifying is worth as much as adding.**",
     "**Technical autonomy, human decisions.**",
     "**A negative result is a result**: it changes the specification too.",
     "**There is a finish line**: for the spec and every improvement cycle.",
     "**Confidentiality**: no real data in git; on real systems only reads."]),
   ("Risk decides the work", VIOLET, "Every question Q carries **RE = Prob. × Imp.**, revised at each review", "run",
    [("P, chance the hypothesis is false", "**1** sources agree, or already proven · **2** hints, no proof on the case · **3** no evidence"),
     ("I, impact on the specification", "**1** a line · **2** a section · **3** architecture, principles or several decisions"),
     ("Priority A", "blocks other entries or a milestone criterion, or RE ≥ 6: prototype or differential"),
     ("Priority B", "RE 3–4: research, a prototype if sources are not enough; closed only with evidence, or deferred with the reason"),
     ("Priority C", "RE ≤ 2: research or a note, no prototype")]),
   ("Types of turn", VIOLET, None, "run",
    [("Inventory", "what the reference does: rows in `parity.md`, gaps as Q entries"),
     ("Research", "a choice between technologies: primary sources, dated; always the simplest alternative too"),
     ("Prototype", "a technical hypothesis: minimal code on synthetic data, real measurements"),
     ("Differential", "same input on the reference and on the prototype, outputs compared cell by cell"),
     ("Coherence review", "every 5 turns: rereads the whole specification, risks and milestones, simplifies, writes the commitment review")]),
   ("Criterion and prototype", VIOLET, "Evidence counts only if the criterion was written before collecting it", "run",
    [("Numbered points", "each one measurable, with its threshold"),
     ("Strictest reading", "an ambiguous point counts in its strictest reading; a criterion reinterpreted after seeing the data caps the verdict at “partial”"),
     ("Calibration and validation", "a check on calibration data is in-sample and does not count for milestones; a validation seed already read is spent"),
     ("Cases, examiner, bench", "kept apart for tasks and judges too; the bench triggers the product's guarantees"),
     ("Criterion review", "the bench is first tried on throwaway data; then, before a run that counts, a fresh subagent looks for what would make it pass wrongly"),
     ("Delegation", "long, bounded work can go to a cheaper model; criterion, verdict and reviewers never do"),
     ("Prototype", "one thing proven · exact versions, fixed seed · nothing left running · real output, never rewritten · with an LLM: spending cap in the code, only synthetic data, spread measured, a fix counts if the trace shows it")]),
   ("Verdict, independent check, scope", VIOLET, None, "run",
    [("confirmed", "only if every point of the criterion is yes"),
     ("partial", "lists the failed points: each becomes a Q entry or an accepted risk"),
     ("refuted", "the section is rewritten with the chosen alternative"),
     ("inconclusive", "three approaches, none worked: with the reason"),
     ("Independent check", "for impact 3, a decision revised or one-way, a principle touched, a “refuted”, an open A entry. The agent writes its verdict first; a fresh subagent, not knowing it, rereads criterion, code and output for the flaw that would overturn it. For impact 3: a human or a model of another family."),
     ("Scope", "a counting flaw is fixed. A scope flaw (the run proves less than the question asks) means repeating the measurement, or a “Scope” line with the Q entry that closes it: for a milestone such a verdict counts as “partial”.")]),
   ("Markers in the specification", VIOLET, None, "kvm:124",
    [("[to verify]", "a hypothesis, with a Q entry in the backlog"),
     ("[verified: P-NNN]", "proven by prototype NNN, with measurements"),
     ("[documented: source]", "a primary source that states it"),
     ("[provisional]", "awaits a decision of the person"),
     ("D<n>", "decision log, with the reason")]),
   ("Who decides", AMBER, "The agent asks nothing during a turn", "run",
    [("Agent", "libraries, versions, formats, protocols; structure of components and files; risk and order of entries; verdicts"),
     ("Person", "scope, principles, out of scope, success conditions; any spending and credentials; reviews, accepted risks, merge and push"),
     ("In between", "product choices: a U question with a recommendation and a provisional choice adopted meanwhile")]),
   ("Commitment review", AMBER, "One page for the person at every coherence review", "ul",
    ["what changed · the five main risks left · the pending questions · the state of milestones and accepted risks · the measures · the proposal",
     "at most one review pending: the next one replaces it once only, then the loop stops. Silence confirms nothing: the choices stay provisional"]),
   ("The check script", TEAL, "`check.py` before every commit: exit 1 on errors, a check not run is one", "ul",
    ["turn counter and journal · every `[to verify]` with its entry · cited D and Q exist, every D covered · complete `OUTCOME.md` · size of `state.md` and `journal.md`",
     "after LCA: the change plan, the changes archived since the last review, the gates of open entries, success conditions without a change"]),
  ],
  art_title="Everything lives in versioned files",
  codes=["Codes", [("Q", "open question"), ("D", "decision"), ("P", "principle"), ("U", "question for the person"), ("CS", "success condition"),
                   ("P-NNN", "prototype"), ("R<NN>", "commitment review"), ("RE", "risk exposure")]],
  arts=[("docs/architecture.md", "the specification: principles, decisions D", 1),
        ("state.md · state-archive.md", "milestones, backlog, plan; closed entries", 1),
        ("journal.md · reviews/R<NN>.md", "entry per turn or event; reviews", 1),
        ("prototypes/NNN-slug/ · bench.csv", "code, OUTCOME.md; shared data", 1),
        ("reference.md · parity.md", "the system to replicate, its inventory", 1),
        ("openspec/", "after LCA: changes, archived specs", 2),
        ("skills/spirale/ · HANDOFF.md", "the skill, check.py; where work stopped", 0)],
  example=dict(label="EXAMPLE: THE PROMPTS", title="A new project, from draft 1 to code", sub="Agenda, booking for a medical practice",
   steps=[("1 · Draft 1", "reread scope and principles yourself: the loop optimizes only what it finds written", "Write draft 1 of the Agenda specification: scope, principles, out of scope, success conditions; every hypothesis `[to verify]`", 1),
          ("2 · Project", "once only; then `git switch -c spirale`", "Fill in `project.md`: paths, prototype environment, models, end-to-end run", 1),
          ("3 · First turn", "creates state and journal, and the backlog from every `[to verify]`", "`/spirale`", 1),
          ("4 · Loop", "one turn, one commit, until it stops. One entry: `/spirale Q7`", "`sh …/templates/loop.sh`", 1),
          ("5 · Review", "every 5 turns, read `reviews/R02.md` and answer", "R02 confirmed. U3: I choose B. I accept the risk on Q12.", 1),
          ("6 · LCA, then code", "`openspec init`; `/spirale` writes the plan; then change by change, up to IOC", "Plan confirmed: propose the first change with OpenSpec.", 2)]),
  foot="Boehm's spiral, run by an agent"),
 "it": dict(
  out="it/docs/spirale-a3", title="Spirale", tag="progettare per evidenze",
  sub="Prima di scrivere il codice, un agente verifica le scelte tecniche una alla volta, con le prove. Quando la specifica è pronta, il codice si scrive una change alla volta con OpenSpec. Il prodotto della spirale è **la specifica**: i prototipi sono usa e getta e servono solo a decidere.",
  use=("Quando usarlo", "progetto nuovo con molte incertezze tecniche · rifacimento di un sistema esistente (il «riferimento») · scelta tra tecnologie da motivare con le misure"),
  nouse=("Quando no", "piccole modifiche a codice in produzione coperto da test · domande di prodotto o di mercato · specifica già decisa: si parte da OpenSpec"),
  p1=dict(label="FASE 1 · SPECIFICA", title="La spirale: decidere l'architettura con le prove",
          facts=["**Domanda** quale architettura regge?   **Prova** un prototipo usa e getta, `ESITO.md`   **Unità** questione Q → evidenza → decisione D",
                 "**Scrive** specifica, stato, diario, prototipi   **Non tocca** `openspec/`, codice del prodotto   **Un giro** = un'iterazione = un commit"]),
  steps=[("1 · Scegli", "Leggi `progetto.md`, poi stato e diario per ID. Prendi la questione aperta (Q) a rischio più alto (**RE**); a parità, la più economica da provare. Ogni 5 giri: una revisione di coerenza."),
         ("2 · Fissa il criterio", "Domanda, ipotesi e punti numerati con le loro soglie, in `ESITO.md` prima di eseguire e mai cambiati. Taratura separata dalla verifica. Per un traguardo, un sottoagente nuovo rivede prima il criterio."),
         ("3 · Raccogli l'evidenza", "Un inventario del riferimento, una ricerca su fonti primarie, un prototipo minimo o un differenziale con il sistema da replicare. Dati sintetici, versioni fissate, un comando unico per rieseguire, al massimo tre approcci."),
         ("4 · Giudica e aggiorna", "Ogni punto sì o no: confermata solo se tutti sì. Verifica indipendente quando il verdetto pesa, e sua portata. Marcatori, decisione (D) e nuove questioni nella specifica; poi stato, diario, script di controllo e **un commit**.")],
  start="bozza 1", lca="LCA", lca_sub=["specifica", "pronta"], back="ritorno",
  legend=[("start", "bozza 1: ipotesi marcate `[da verificare]`"), ("lco", "traguardo LCO"),
          ("rev", "revisione d'impegno: ogni 5 giri, o ogni 5 change dopo LCA, la persona conferma")],
  stop=("Il ciclo si ferma quando", "LCA è raggiunto · non ci sono voci aperte · va scritta una revisione e la precedente è ancora in attesa · tre giri di fila non portano progressi · serve la persona. Poi l'agente riscrive `HANDOFF.md`."),
  p2=dict(label="FASE 2 · IMPLEMENTAZIONE", title="OpenSpec: costruire il prodotto, una change alla volta",
          facts=["**Domanda** cosa deve fare questa change?   **Prova** scenari verificati dai test del prodotto   **Unità** change → specifiche → codice",
                 "**Scrive** `openspec/`, codice del prodotto   **Non tocca** scopo, principi, decisioni D"]),
  chain=["piano", "proposta", "specifiche", "design", "codice", "archivio"], each="per ogni change del piano",
  rows=[("Piano", "elenco ordinato delle change in `stato.md`: ogni riga dice quali D, Q e condizioni di successo copre; una D non coperta è architettura che non verrà costruita. Coerente a ogni revisione e prima di ogni proposta; lo conferma la persona. L'autonomia dell'agente dopo LCA sta in `progetto.md`."),
        ("Proposta", "cita le D, i P e le Q che implementa e la sua riga nel piano; non riapre scelte già provate; elenca le domande U che lascia aperte e le scelte provvisorie che adotta"),
        ("Specifiche", "requisiti e scenari che un test può verificare: descrivono un comportamento, non scelgono l'architettura"),
        ("Design", "riprende le scelte dalla specifica e dagli `ESITO.md`, citandoli; una scelta che vincola altre change diventa una riga D; una voce C può chiudersi qui, una B solo con un'evidenza; su garanzie, numeri o dati: criterio qui prima del codice, rivisto per traguardi, voci A o impatto 3"),
        ("Codice", "scritto dalle specifiche, non copiato dai prototipi: i prototipi sono evidenze, non fondamenta"),
        ("Archivio", "ogni D citata si confronta con il codice e si corregge dove differisce; i task non completati si completano o passano a una change nominata; le voci chiuse vanno in `stato-archivio.md`; il contatore delle change archiviate cresce di uno; un evento nel diario")],
  blocks=[
   ("Ritorno alla spirale: la change si ferma su", "ret",
    [("un'incertezza tecnica che il design non chiude", "voce Q e un giro di `/spirale`"),
     ("un principio P o una decisione D che non regge", "LCA riaperto, o un nuovo incremento"),
     ("una scelta di prodotto", "domanda U per la persona")]),
   ("La change della prova", "p",
    "La prova di un traguardo ha una change sua, con solo la prova: banco, criterio, misure. Le correzioni stanno prima, in una change di consolidamento; il criterio si scrive a prodotto congelato. Se fallisce, si corregge in un'altra change e si ripete su dati nuovi."),
   ("Cadenza ed eventi dopo LCA", "p",
    "Un contatore in `stato.md` conta le change archiviate dall'ultima revisione di coerenza: avviso alla quinta, errore dalla sesta. Il lavoro fuori da un giro lascia nel diario un **evento**. Interfaccia e agente possono seguire un **modo leggero**, con un criterio di fine (`due-modi.md`)."),
  ],
  miles=[
   ("LCO", "Life Cycle Objectives", "", "p",
    "Obiettivi concordati: scopo, principi, fuori ambito e **condizioni di successo** confermati dalla persona. Le condizioni di successo sono numerate (CS1, CS2…) e portano la loro misura: a LCA ognuna ha un test, un banco o una prova P-NNN, oppure un rischio accettato. Se il prodotto ha un'interfaccia, almeno una riguarda l'uso."),
   ("LCA", "Life Cycle Architecture", "Pronta per il codice, se valgono tutte", "ol",
    ["nessuna voce aperta di priorità A",
     "nessun `[da verificare]` architetturale senza una voce Q o un rischio accettato",
     "ogni decisione D coperta da un prototipo, da una fonte o da una decisione della persona",
     "una prova dall'inizio alla fine con il modello di produzione sul banco dichiarato in `progetto.md`, confermata con portata piena e verificata su dati non usati per tarare, oppure rischi accettati",
     "l'ultima revisione d'impegno confermata"]),
   ("IOC", "Initial Operational Capability", "Prodotto funzionante", "ul",
    ["ogni change del piano archiviata, o rinviata dalla persona",
     "nessuna voce aperta di priorità A, o un rischio accettato",
     "la prova dall'inizio alla fine di LCA 4 ripetuta sul prodotto, stesso banco e stessa soglia",
     "ogni condizione di successo misurata sul prodotto (anche una prova d'uso), o rischio accettato",
     "la conferma della persona"]),
   ("+", "Dopo LCA", "Voci, rischi accettati, incrementi", "ul",
    ["**Voce nuova**: dichiara quali P, D o P-NNN tocca. Se non ne contraddice nessuna va in «Dopo LCA» e non blocca; le voci A e B dicono prima di quale change vanno chiuse. Se ne contraddice una: LCA riaperto, o un incremento.",
     "**Incremento**: una funzione che cambia principi o decisioni provate, con i suoi LCO, LCA e IOC, stessi criteri, stesso ciclo; ogni criterio ha la sua voce dall'inizio.",
     "**Rischio accettato**: una riga in `stato.md`, scritta dopo la risposta della persona."]),
  ],
  cards=[
   ("Dieci principi", VIOLET, None, "ol",
    ["**Evidenze prima delle opinioni**: ogni affermazione dice da dove viene.",
     "**Il rischio decide** l'ordine e la quantità di lavoro.",
     "**Criterio fissato prima di misurare**, mai cambiato dopo.",
     "**Una questione, un commit per giro**: il ciclo si ferma e riprende.",
     "**Prototipi minimi e usa e getta**: ognuno dimostra una sola cosa.",
     "**Semplificare vale quanto aggiungere.**",
     "**Autonomia tecnica, decisioni umane.**",
     "**Un esito negativo è un risultato**: cambia anch'esso la specifica.",
     "**C'è un traguardo**: per la specifica e per ogni ciclo di miglioramento.",
     "**Riservatezza**: nessun dato reale in git; sui sistemi reali solo letture."]),
   ("Il rischio decide il lavoro", VIOLET, "Ogni questione Q porta **RE = Prob. × Imp.**, rivisto a ogni revisione", "run",
    [("P, probabilità che l'ipotesi sia falsa", "**1** fonti concordi, o già provato · **2** indizi, nessuna prova sul caso · **3** nessuna evidenza"),
     ("I, impatto sulla specifica", "**1** una riga · **2** una sezione · **3** architettura, principi o più decisioni"),
     ("Priorità A", "blocca altre voci o un criterio del traguardo, oppure RE ≥ 6: prototipo o differenziale"),
     ("Priorità B", "RE 3–4: ricerca, prototipo se le fonti non bastano; si chiude solo con un'evidenza, o si rinvia con il motivo"),
     ("Priorità C", "RE ≤ 2: ricerca o annotazione, nessun prototipo")]),
   ("Tipi di giro", VIOLET, None, "run",
    [("Inventario", "cosa fa il riferimento: righe in `parita.md`, lacune come voci Q"),
     ("Ricerca", "scelta tra tecnologie: fonti primarie datate; sempre anche l'alternativa semplice"),
     ("Prototipo", "un'ipotesi tecnica: codice minimo su dati sintetici, misure reali"),
     ("Differenziale", "stesso input sul riferimento e sul prototipo, output confrontati cella per cella"),
     ("Revisione di coerenza", "ogni 5 giri: rilegge l'intera specifica, rischi e traguardi, semplifica, scrive la revisione d'impegno")]),
   ("Criterio e prototipo", VIOLET, "Un'evidenza vale solo se il criterio è stato scritto prima di raccoglierla", "run",
    [("Punti numerati", "ognuno misurabile, con la sua soglia"),
     ("Lettura più severa", "un punto ambiguo vale nella lettura più severa; un criterio reinterpretato dopo i dati dà al più «parziale»"),
     ("Taratura e verifica", "un controllo sui dati di taratura è in campione e non conta per i traguardi; un seme di verifica già letto è consumato"),
     ("Casi, esaminatore, banco", "separati anche compiti e giudici; il banco fa scattare le garanzie del prodotto"),
     ("Revisione del criterio", "banco provato prima su dati a perdere; poi un sottoagente nuovo cerca che cosa farebbe passare a torto il criterio"),
     ("Deleghe", "il lavoro lungo e delimitato può andare a un modello più economico; criterio, verdetto e revisori mai"),
     ("Prototipo", "una sola cosa dimostrata · versioni esatte, seme fisso · nulla resta acceso · output reale, mai riscritto · con un LLM: tetto di spesa nel codice, solo dati sintetici, forbice misurata, correzione valida se la traccia la mostra")]),
   ("Verdetto, verifica indipendente, portata", VIOLET, None, "run",
    [("confermata", "solo se tutti i punti del criterio sono sì"),
     ("parziale", "elenca i punti falliti: ognuno diventa voce Q o rischio accettato"),
     ("smentita", "la sezione si riscrive con l'alternativa scelta"),
     ("non concluso", "tre approcci, nessuno ha funzionato: con il motivo"),
     ("Verifica indipendente", "per impatto 3, una decisione rivista o a senso unico, un principio toccato, una «smentita», una voce A aperta. L'agente scrive prima il proprio verdetto; un sottoagente nuovo, senza conoscerlo, rilegge criterio, codice e output e cerca il difetto che lo rovescerebbe. Per impatto 3: un umano o un modello di un'altra famiglia."),
     ("Portata", "un difetto di conteggio si corregge. Un difetto di portata (la prova dimostra meno di quanto chiede la domanda) fa ripetere la misura, o va nella riga «Portata» con la voce Q che lo chiude: per un traguardo quel verdetto vale «parziale».")]),
   ("Marcatori nella specifica", VIOLET, None, "kvm:124",
    [("[da verificare]", "un'ipotesi, con una voce Q nel backlog"),
     ("[verificato: P-NNN]", "provata dal prototipo NNN, con misure"),
     ("[documentato: fonte]", "una fonte primaria che lo afferma"),
     ("[provvisorio]", "attende una decisione della persona"),
     ("D<n>", "registro delle decisioni, con il perché")]),
   ("Chi decide", AMBER, "L'agente non fa domande durante un giro", "run",
    [("Agente", "librerie, versioni, formati, protocolli; struttura di componenti e file; rischio e ordine delle voci; verdetti"),
     ("Persona", "scopo, principi, fuori ambito, condizioni di successo; ogni spesa e le credenziali; revisioni, rischi accettati, merge e push"),
     ("In mezzo", "scelte di prodotto: domanda U con una raccomandazione e una scelta provvisoria adottata nel frattempo")]),
   ("Revisione d'impegno", AMBER, "Una pagina per la persona a ogni revisione di coerenza", "ul",
    ["cosa è cambiato · i cinque rischi principali rimasti · le domande in attesa · lo stato dei traguardi e dei rischi accettati · le misure · la proposta",
     "al più una revisione in attesa: la successiva la sostituisce una volta sola, poi il ciclo si ferma. Il silenzio non conferma nulla: le scelte restano provvisorie"]),
   ("Lo script di controllo", TEAL, "`controlla.py` prima di ogni commit: uscita 1 sugli errori, anche un controllo non eseguito", "ul",
    ["contatore dei giri e diario · ogni `[da verificare]` con la sua voce · D e Q citate esistenti, ogni D coperta · `ESITO.md` completi · dimensione di `stato.md` e `diario.md`",
     "dopo LCA: il piano delle change, le change archiviate dall'ultima revisione, i cancelli delle voci aperte, le condizioni di successo senza una change"]),
  ],
  art_title="Tutto vive in file versionati",
  codes=["Sigle", [("Q", "questione aperta"), ("D", "decisione"), ("P", "principio"), ("U", "domanda per la persona"), ("CS", "condizione di successo"),
                   ("P-NNN", "prototipo"), ("R<NN>", "revisione d'impegno"), ("RE", "esposizione al rischio")]],
  arts=[("docs/architettura.md", "la specifica: principi, decisioni D", 1),
        ("stato.md · stato-archivio.md", "traguardi, backlog, piano; voci chiuse", 1),
        ("diario.md · revisioni/R<NN>.md", "voce per giro o evento; revisioni", 1),
        ("prototipi/NNN-slug/ · banco.csv", "codice, ESITO.md; dati condivisi", 1),
        ("riferimento.md · parita.md", "il sistema da replicare, il suo inventario", 1),
        ("openspec/", "dopo LCA: change, specifiche archiviate", 2),
        ("skills/spirale/ · HANDOFF.md", "skill e controlla.py; nota di passaggio", 0)],
  example=dict(label="ESEMPIO: I PROMPT", title="Un progetto nuovo, dalla bozza 1 al codice", sub="Agenda, prenotazioni per uno studio medico",
   steps=[("1 · Bozza 1", "rileggi tu scopo e principi: il ciclo ottimizza solo ciò che trova scritto", "Scrivi la bozza 1 della specifica di Agenda: scopo, principi, fuori ambito, condizioni di successo; ipotesi `[da verificare]`", 1),
          ("2 · Progetto", "una volta sola; poi `git switch -c affinamento`", "Compila `progetto.md`: percorsi, ambiente dei prototipi, modelli, prova completa", 1),
          ("3 · Primo giro", "crea stato e diario; il backlog da ogni `[da verificare]`", "`/spirale`", 1),
          ("4 · Ciclo", "un giro, un commit; si ferma da solo. Una voce sola: `/spirale Q7`", "`sh …/modelli/ciclo.sh`", 1),
          ("5 · Revisione", "ogni 5 giri, leggi `revisioni/R02.md` e rispondi", "R02 confermata. U3: scelgo la B. Accetto il rischio su Q12.", 1),
          ("6 · LCA, poi codice", "`openspec init`; `/spirale` scrive il piano, poi una change alla volta fino a IOC", "Piano confermato: proponi la prima change con OpenSpec.", 2)]),
  foot="La spirale di Boehm, eseguita da un agente"),
}

CSS = """
@page { size: 420mm 297mm; margin: 0 }
* { box-sizing: border-box }
html, body { margin: 0; background: #fff }
body { font: 9.5px/1.3 'Noto Sans', Inter, 'Segoe UI', Helvetica, Arial, sans-serif; color: #111827;
       -webkit-print-color-adjust: exact; print-color-adjust: exact }
code { font: 600 0.93em 'Noto Sans Mono', 'DejaVu Sans Mono', Menlo, Consolas, monospace; color: inherit }
b { font-weight: 700 }
p, ol, ul, dl, dd, h1, h2, h3 { margin: 0; padding: 0 }
.page { width: PWpx; height: PHpx; padding: PAD_Ypx PAD_Xpx; display: flex; flex-direction: column;
        justify-content: space-between; overflow: hidden }
.page > * { flex: none }
.run + .run { margin-top: 2px } .run b { color: var(--c) }
.mute { color: #6b7280 }
header { display: grid; grid-template-columns: auto 1fr 400px auto; column-gap: 22px; align-items: center;
         padding-bottom: 9px; border-bottom: 1px solid #e5e7eb }
header h1 { font-size: 38px; line-height: 1; letter-spacing: -0.4px }
header h1 span { font-size: 19px; font-weight: 600; color: #6d28d9; margin-left: 14px; letter-spacing: 0 }
header .sub { font-size: 11.5px; line-height: 1.38; color: #6b7280 }
header .sub b { color: #111827 }
header .when { font-size: 9.8px; line-height: 1.34; color: #6b7280 }
header .when b { color: #111827 }
header .when p + p { margin-top: 3px }
header .ver { text-align: right; font-size: 9.5px; line-height: 1.3; color: #6b7280 }
header .ver b { display: block; font-size: 16px; color: #111827; line-height: 1.15 }
.phases { position: relative; height: BANDpx }
.panel { position: absolute; top: 0; height: BANDpx; border-radius: 14px; padding: 12px 18px 11px;
         display: flex; flex-direction: column }
.p1 { left: 0; width: P1Wpx; background: #faf5ff; border: 1px solid #ddd6fe }
.p2 { left: P2Xpx; right: 0; background: #f0fdfa; border: 1px solid #99f6e4 }
.panel .label { font-size: 9.5px; font-weight: 700; letter-spacing: 0.8px; display: flex; justify-content: space-between }
.panel .label span { font-weight: 400; letter-spacing: 0; color: #6b7280 }
.p1 .label, .p1 h3 { color: #6d28d9 } .p2 .label, .p2 h3 { color: #0f766e }
.panel h2 { font-size: 15.5px; line-height: 1.3; margin-bottom: 1px }
.facts { color: #6b7280; white-space: pre-wrap } .facts b { color: #111827 }
.steps { width: 408px; margin-top: 6px }
.steps h3 { font-size: 12.5px; margin-top: 5px }
.foot1 { margin-top: auto; border-top: 1px solid #ddd6fe; padding-top: 6px }
.legend { display: flex; flex-wrap: wrap; gap: 3px 20px; align-items: center; margin-bottom: 4px }
.legend span { display: inline-flex; align-items: center; gap: 6px }
.overlay { position: absolute; left: 0; top: 0; pointer-events: none }
.chain { display: flex; align-items: center; margin: 22px 0 12px }
.chip { border: 1px solid #0f766e; background: #fff; color: #0f766e; font-weight: 700; border-radius: 6px;
        padding: 3px 9px; font-size: 10.5px; white-space: nowrap }
.pill { background: #111827; color: #fff; font-weight: 700; border-radius: 99px; padding: 3px 11px; font-size: 11px;
        white-space: nowrap }
.chain i { flex: 1; min-width: 16px; height: 0; border-top: 1.4px solid #0f766e; margin: 0 6px 0 3px; position: relative }
.chain i::after { content: ''; position: absolute; right: -4px; top: -4.2px; border: 3.5px solid transparent;
                  border-left: 6px solid #0f766e; border-right: 0 }
.each { flex: 6; display: flex; align-items: center; border: 1px dashed #0f766e; border-radius: 8px; padding: 5px;
        position: relative }
.each em { position: absolute; left: 0; right: 0; top: -15px; text-align: center; font-style: normal; font-weight: 600;
           font-size: 9.5px; color: #0f766e }
dl.kv { display: grid; grid-template-columns: var(--k) 1fr; gap: 3px 8px }
dl.kv dt { font-weight: 700 }
dl.kv.m dt { font: 600 9.4px 'Noto Sans Mono', 'DejaVu Sans Mono', monospace; color: var(--c); padding-top: 1px }
.blocks { margin-top: auto; border-top: 1px solid #99f6e4; padding-top: 6px; display: grid;
          grid-template-columns: 1.14fr 1.08fr 1fr; column-gap: 18px }
.blocks h3, .foot1 h3 { font-size: 10.5px; margin-bottom: 2px }
.ret { display: grid; grid-template-columns: 1fr; gap: 2px }
.ret div b { color: #0f766e } .ret div span { font-weight: 600 }
.miles { display: grid; grid-template-columns: 0.82fr 1.3fr 1fr 1.1fr; gap: 10px }
.mile { border: 1px solid #e5e7eb; border-radius: 10px; padding: 6px 12px 7px }
.mile .h { display: flex; align-items: baseline; gap: 8px; margin-bottom: 4px }
.mile .h b { font-size: 12px } .mile .h .pill { align-self: center }
.mile .h span.mute { margin-left: auto; text-align: right }
ol, ul { padding-left: 15px }
ul { list-style: none; padding-left: 0 }
ul li { padding-left: 10px; position: relative }
ul li::before { content: ''; position: absolute; left: 1px; top: 0.52em; width: 3.5px; height: 3.5px; border-radius: 50%;
                background: var(--c, #6b7280) }
li + li { margin-top: 1.5px }
ol li::marker { font-weight: 700; color: var(--c, #111827) }
.cards { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px }
.col { display: flex; flex-direction: column; gap: 6px }
.col .card:last-child { flex: 1 }
.card { break-inside: avoid; border: 1px solid #e5e7eb; border-left: 5px solid var(--c); border-radius: 10px;
        padding: 5px 11px 7px 12px }
.card h3 { font-size: 13px; color: var(--c); line-height: 1.3 }
.card .intro { color: #6b7280; margin-bottom: 3px }
.card h3 + :not(.intro) { margin-top: 3px }
table.risk { border-collapse: collapse; width: 100%; margin-bottom: 5px }
table.risk th { font-weight: 700; color: var(--c); text-align: left; padding: 0 6px 1px }
table.risk td { border-top: 1px solid #e5e7eb; padding: 2px 6px; vertical-align: top }
table.risk td:first-child, table.risk th:first-child { padding-left: 0; width: 27% }
.files .top { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 4px }
.files .top b.t { font-size: 12px }
.files .top span { color: #6b7280 } .files .top span b { color: #111827 }
.arts { display: grid; grid-template-columns: repeat(7, 1fr); gap: 5px 6px }
.art { background: #f9fafb; border: 1px solid #e5e7eb; border-radius: 7px; padding: 3px 8px 4px; font-size: 9.5px;
       color: #6b7280; line-height: 1.28; white-space: nowrap }
.art code { display: block; font-size: 9.5px; color: var(--c) }
.ex { display: grid; grid-template-columns: 176px 1.6fr 1.15fr 0.95fr 1fr 1fr 1.3fr; column-gap: 12px; border: 1px solid #e5e7eb;
      border-radius: 10px; background: #f9fafb; padding: 5px 12px 6px }
.ex .lab small { display: block; font-size: 9.5px; font-weight: 700; letter-spacing: 0.8px; color: #b45309 }
.ex .lab b { display: block; font-size: 12px; line-height: 1.22 }
.ex .lab span { display: block; color: #6b7280; font-size: 9px; line-height: 1.25; margin-top: 2px }
.step { display: flex; flex-direction: column; justify-content: space-between; gap: 3px }
.step p b { color: var(--c) } .step p code { white-space: nowrap }
.say { background: #fff; border: 1px solid #d1d5db; border-radius: 7px 7px 7px 0; padding: 2px 8px 3px; font-style: italic; font-size: 9.2px }
.say code { font-style: normal }
.say::before { content: '›'; color: var(--c); font-weight: 700; font-style: normal; margin-right: 5px }
"""

def f(s):
    """Escapes, then turns **bold** and backtick code into tags."""
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return re.sub(chr(96) + "(.+?)" + chr(96), r"<code>\1</code>", s)

def at(cx, cy, r0, r1, turns, frac):
    th = turns * 2 * math.pi * frac + math.pi
    r = r0 + (r1 - r0) * frac
    return cx + r * math.cos(th), cy + r * math.sin(th)

def overlay(t):
    """The spiral inside the first panel, the LCA milestone between the two and the way back."""
    cx, cy, r0, r1, turns = P1W - 122, 196, 26, 88, 2.5
    q, gx, by = 86, (P1W + P2X) / 2, BAND - 96
    font = "font-family=\"'Noto Sans', sans-serif\""
    o = [f"<svg class='overlay' width='{CW}' height='{BAND}' viewBox='0 0 {CW} {BAND}'>"
         f"<defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#c4b5fd'/><stop offset='1' stop-color='{VIOLET}'/></linearGradient>"
         f"<marker id='ar' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='3' markerHeight='3' orient='auto'><path d='M0 0L10 5L0 10z' fill='{VIOLET}'/></marker>"
         f"<marker id='at' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='6' markerHeight='6' orient='auto'><path d='M0 0L10 5L0 10z' fill='{TEAL}'/></marker></defs>"]
    o.append(f"<line x1='{cx-q-18}' y1='{cy}' x2='{cx+r1}' y2='{cy}' stroke='#ddd6fe' stroke-dasharray='3 5'/>")
    o.append(f"<line x1='{cx}' y1='{cy-q-18}' x2='{cx}' y2='{cy+q+18}' stroke='#ddd6fe' stroke-dasharray='3 5'/>")
    for n, (dx, dy) in enumerate([(-1, -1), (1, -1), (1, 1), (-1, 1)], 1):   # the four steps, clockwise
        o.append(f"<circle cx='{cx+dx*q}' cy='{cy+dy*q}' r='10' fill='#fff' stroke='#c4b5fd'/>")
        o.append(f"<text x='{cx+dx*q}' y='{cy+dy*q+3.8}' font-size='10.5' font-weight='700' fill='{VIOLET}' text-anchor='middle' {font}>{n}</text>")
    pts = [at(cx, cy, r0, r1, turns, i / 420) for i in range(421)]
    o.append("<path d='M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "' fill='none' stroke='url(#g)' stroke-width='5.5' stroke-linecap='round'/>")
    ex, ey = pts[-1]
    o.append(f"<path d='M{ex:.1f} {ey:.1f} L{P2X-5} {ey:.1f}' stroke='{VIOLET}' stroke-width='5.5' marker-end='url(#ar)' fill='none'/>")
    o.append(f"<circle cx='{cx}' cy='{cy}' r='20' fill='#fff' stroke='{VIOLET}' stroke-width='2'/>")
    o.append(f"<text x='{cx}' y='{cy+3.2}' font-size='8.6' font-weight='700' fill='{VIOLET}' text-anchor='middle' {font}>{html.escape(t['start'])}</text>")
    lx, ly = at(cx, cy, r0, r1, turns, 0.5 / turns)
    o.append(f"<rect x='{lx-6.5:.1f}' y='{ly-6.5:.1f}' width='13' height='13' transform='rotate(45 {lx:.1f} {ly:.1f})' fill='{INK}' stroke='#fff' stroke-width='2'/>")
    for k in (1, 2):
        rx, ry = at(cx, cy, r0, r1, turns, k / turns)
        o.append(f"<circle cx='{rx:.1f}' cy='{ry:.1f}' r='8.5' fill='{AMBER}' stroke='#fff' stroke-width='2'/>")
        o.append(f"<text x='{rx:.1f}' y='{ry+3.1:.1f}' font-size='8.8' font-weight='700' fill='#fff' text-anchor='middle' {font}>R</text>")
    o.append(f"<rect x='{gx-25}' y='{ey-14:.1f}' width='50' height='28' rx='14' fill='{INK}'/>")
    o.append(f"<text x='{gx}' y='{ey+4.8:.1f}' font-size='13.5' font-weight='700' fill='#fff' text-anchor='middle' {font}>{t['lca']}</text>")
    for i, l in enumerate(t["lca_sub"]):
        o.append(f"<text x='{gx}' y='{ey+29+i*12.5:.1f}' font-size='10' font-weight='600' fill='{INK}' text-anchor='middle' {font}>{html.escape(l)}</text>")
    o.append(f"<path d='M{P2X-3} {by} L{P1W+6} {by}' stroke='{TEAL}' stroke-width='1.6' stroke-dasharray='4 3' marker-end='url(#at)' fill='none'/>")
    o.append(f"<text x='{gx}' y='{by-7}' font-size='10' font-weight='600' fill='{TEAL}' text-anchor='middle' {font}>{html.escape(t['back'])}</text>")
    return "".join(o) + "</svg>"

def body(kind, data, color=MUTE):
    """The content of a card or of a milestone, by kind."""
    if kind == "p":
        return f"<p>{f(data)}</p>"
    if kind in ("ol", "ul"):
        return f"<{kind} style='--c:{color}'>" + "".join(f"<li>{f(x)}</li>" for x in data) + f"</{kind}>"
    if kind.startswith("kv"):
        k, w = kind.split(":")
        return (f"<dl class='kv{' m' if k == 'kvm' else ''}' style='--k:{w}px;--c:{color}'>"
                + "".join(f"<dt>{f(a)}</dt><dd>{f(b)}</dd>" for a, b in data) + "</dl>")
    if kind == "run":
        return "".join(f"<p class='run' style='--c:{color}'><b>{f(a)}</b> {f(b)}</p>" for a, b in data)
    if kind == "risk":
        rows = "".join("<tr>" + "".join(f"<td>{f(c)}</td>" for c in r) + "</tr>" for r in data["rows"])
        return (f"<table class='risk' style='--c:{color}'><tr>" + "".join(f"<th>{c}</th>" for c in data["head"]) + f"</tr>{rows}</table>"
                + body("kv:62", data["prio"]))
    raise ValueError(kind)

def panel_head(d, note=""):
    return (f"<div class='label'>{f(d['label'])}<span>{f(note)}</span></div><h2>{f(d['title'])}</h2>"
            + "".join(f"<div class='facts'>{f(x)}</div>" for x in d["facts"]))

def build(lang, version, stamp):
    t = T[lang]
    lg = dict(t["legend"])
    css = (CSS.replace("PWpx", f"{PW}px").replace("PHpx", f"{PH}px").replace("PAD_Ypx", f"{PAD_Y}px")
              .replace("PAD_Xpx", f"{PAD_X}px").replace("BANDpx", f"{BAND}px").replace("P1Wpx", f"{P1W}px").replace("P2Xpx", f"{P2X}px"))
    o = [f"<!doctype html><html lang='{lang}'><head><meta charset='utf-8'><title>{t['title']}: {t['tag']}, v{version}</title><style>{css}</style></head><body><div class='page'>"]
    o.append(f"<header><h1>{t['title']}<span>{f(t['tag'])}</span></h1><p class='sub'>{f(t['sub'])}</p>"
             f"<div class='when'><p><b>{f(t['use'][0])}</b> {f(t['use'][1])}</p><p><b>{f(t['nouse'][0])}</b> {f(t['nouse'][1])}</p></div>"
             f"<div class='ver'><b>v{version}</b>{stamp}<br>{REPO}</div></header>")
    # the two phases
    steps = "".join(f"<h3>{f(a)}</h3><p>{f(b)}</p>" for a, b in t["steps"])
    legend = (f"<span><svg width='13' height='13'><circle cx='6.5' cy='6.5' r='5' fill='#fff' stroke='{VIOLET}' stroke-width='2'/></svg>{f(lg['start'])}</span>"
              f"<span><svg width='13' height='13'><rect x='2.5' y='2.5' width='8' height='8' transform='rotate(45 6.5 6.5)' fill='{INK}'/></svg>{f(lg['lco'])}</span>"
              f"<span><svg width='14' height='14'><circle cx='7' cy='7' r='6.5' fill='{AMBER}'/><text x='7' y='9.8' font-size='7.8' font-weight='700' fill='#fff' text-anchor='middle' font-family='Noto Sans'>R</text></svg>{f(lg['rev'])}</span>")
    o.append(f"<section class='phases'><div class='panel p1'>{panel_head(t['p1'], t['foot'])}<div class='steps'>{steps}</div>"
             f"<div class='foot1'><div class='legend'>{legend}</div><p><b style='color:{VIOLET}'>{f(t['stop'][0])}</b> {f(t['stop'][1])}</p></div></div>")
    chips = t["chain"]
    inner = "<i></i>".join(f"<span class='chip'>{f(c)}</span>" for c in chips[1:])
    chain = (f"<div class='chain'><span class='chip'>{f(chips[0])}</span><i></i><div class='each'><em>{f(t['each'])}</em>{inner}</div>"
             f"<i></i><span class='pill'>IOC</span></div>")
    blocks = ""
    for title, kind, data in t["blocks"]:
        if kind == "ret":
            inner = "<div class='ret'>" + "".join(f"<div>{f(a)} <b>→</b> <span>{f(b)}</span></div>" for a, b in data) + "</div>"
        else:
            inner = f"<p>{f(data)}</p>"
        blocks += f"<div><h3>{f(title)}</h3>{inner}</div>"
    o.append(f"<div class='panel p2'>{panel_head(t['p2'])}{chain}{body('kv:62', t['rows'])}<div class='blocks'>{blocks}</div></div>"
             f"{overlay(t)}</section>")
    # milestones, in the order they are reached
    o.append("<section class='miles'>" + "".join(
        f"<div class='mile'><div class='h'><span class='pill'>{key}</span><b>{f(full)}</b><span class='mute'>{f(head)}</span></div>{body(kind, data, INK)}</div>"
        for key, full, head, kind, data in t["miles"]) + "</section>")
    # rules of the method
    cards = [f"<div class='card' style='--c:{color}'><h3>{f(title)}</h3>" + (f"<p class='intro'>{f(intro)}</p>" if intro else "")
             + body(kind, data, color) + "</div>" for title, color, intro, kind, data in t["cards"]]
    assert sorted(i for col in COLUMNS for i in col) == list(range(len(cards))), lang
    o.append("<section class='cards'>" + "".join("<div class='col'>" + "".join(cards[i] for i in col) + "</div>" for col in COLUMNS) + "</section>")
    # files and codes
    name, items = t["codes"]
    codes = f"<b>{f(name)}</b>&nbsp;&nbsp; " + " &nbsp;·&nbsp; ".join(f"<b>{f(k)}</b> {f(v)}" for k, v in items)
    arts = "".join(f"<div class='art' style='--c:{(MUTE, VIOLET, TEAL)[ph]}'><code>{f(n)}</code>{f(d)}</div>" for n, d, ph in t["arts"])
    o.append(f"<section class='files'><div class='top'><b class='t'>{f(t['art_title'])}</b><span>{codes}</span></div><div class='arts'>{arts}</div></section>")
    # an example: the prompts of a new project, in order
    ex = t["example"]
    o.append(f"<section class='ex'><div class='lab'><small>{f(ex['label'])}</small><b>{f(ex['title'])}</b><span>{f(ex['sub'])}</span></div>" + "".join(
        f"<div class='step' style='--c:{(MUTE, VIOLET, TEAL)[ph]}'><p><b>{f(a)}</b> {f(b)}</p><div class='say'>{f(c)}</div></div>" for a, b, c, ph in ex["steps"]) + "</section>")
    o.append("</div></body></html>")
    return "".join(o)

# Run in the page by chromium: what does not fit, and the height left free.
CHECK = """<script>addEventListener('load', () => {
  const page = document.querySelector('.page'), over = [];
  for (const el of document.querySelectorAll('.page, .panel, .mile, .card, .art, .ex, .say, header'))
    if (el.scrollHeight > el.clientHeight + 1 || el.scrollWidth > el.clientWidth + 1)
      over.push(el.className + ': ' + el.textContent.slice(0, 40));
  const used = [...page.children].reduce((s, c) => s + c.getBoundingClientRect().height, 0);
  const st = document.querySelector('.steps').getBoundingClientRect(), ft = document.querySelector('.foot1').getBoundingClientRect();
  const pre = document.createElement('pre'); pre.id = 'chk';
  const dl = document.querySelector('.p2 dl').getBoundingClientRect(), bl = document.querySelector('.blocks').getBoundingClientRect();
  pre.textContent = JSON.stringify({over, p2: Math.round(bl.top - dl.bottom), free: Math.round(page.clientHeight - 2 * PAD_Y - used), steps: Math.round(ft.top - st.bottom),
                                    cards: Math.round(document.querySelector('.cards').getBoundingClientRect().height),
                                    cols: [...document.querySelectorAll('.col')].map(c => Math.round(c.lastElementChild.lastElementChild.getBoundingClientRect().bottom - c.getBoundingClientRect().top + 8)),
                                    bands: [...page.children].map(c => Math.round(c.getBoundingClientRect().height))});
  document.body.append(pre);
});</script>""".replace("PAD_Y", str(PAD_Y))

def chromium(*args):
    return subprocess.run(["chromium", "--headless=new", "--disable-gpu", *args], check=True, capture_output=True, text=True).stdout

def render(lang, version, stamp, root):
    """Writes the PDF of one language and returns its path; fails if the page overflows."""
    page = build(lang, version, stamp)
    base = pathlib.Path(root) / T[lang]["out"]
    base.parent.mkdir(parents=True, exist_ok=True)
    tmp = base.with_suffix(".html")
    try:
        tmp.write_text(page.replace("</body>", CHECK + "</body>"))
        dom = chromium("--dump-dom", "--virtual-time-budget=2000", str(tmp))
        chk = json.loads(html.unescape(re.search(r"<pre id=\"chk\">(.*?)</pre>", dom, re.S).group(1)))
        if not os.environ.get("A3_DRAFT"):   # set it to look at a page that does not fit yet
            assert not chk["over"] and chk["free"] >= 15 and chk["steps"] >= 4 and chk["p2"] >= 4, (lang, chk)
        tmp.write_text(page)
        chromium("--no-pdf-header-footer", f"--print-to-pdf={base.with_suffix('.pdf')}", str(tmp))
    finally:
        tmp.unlink(missing_ok=True)
    return base.with_suffix(".pdf"), chk
