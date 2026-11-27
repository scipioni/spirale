---
description: Aggiorna la nota di passaggio (HANDOFF.md) prima di chiudere la sessione
argument-hint: "[note da aggiungere, es. 'aspetto risposta del fornitore']"
allowed-tools: Bash(git status:*), Bash(git log:*), Bash(git diff:*), Bash(git branch:*), Bash(git stash list:*), Bash(git worktree list:*), Bash(git remote:*), Bash(git ls-files:*), Bash(git check-ignore:*), Bash(docker ps:*), Bash(podman ps:*)
---

Sto chiudendo la sessione su questo progetto. Aggiorna la nota di passaggio
`HANDOFF.md` nella radice: dice a chi riprende, persona o agente, dove si è
interrotto il lavoro.

Stato attuale del repository:

- Branch e distanza dal remote: !`git status -sb 2>/dev/null | head -1 || true`
- Ultimi commit: !`git log --oneline -8 2>/dev/null || true`
- Modifiche non committate: !`git status --short 2>/dev/null || true`
- Branch non mergiati / non pushati: !`git branch -vv 2>/dev/null || true`
- Stash: !`git stash list 2>/dev/null || true`
- Worktree: !`git worktree list 2>/dev/null || true`
- Remote: !`git remote -v 2>/dev/null || true`
- Container Podman attivi: !`podman ps --format '{{.Names}} ({{.Status}})' 2>/dev/null || true`
- Container Docker attivi: !`docker ps --format '{{.Names}} ({{.Status}})' 2>/dev/null || true`

Note dell'utente da includere: $ARGUMENTS

Struttura fissa della nota:

1. Stato al <data assoluta>: obiettivo, fatto, non ancora fatto o provato
2. Git: branch, cosa non è mergiato o pushato
3. In esecuzione: servizi, container, processi lasciati attivi
4. File locali non versionati con segnaposto o segreti da sistemare
5. Prossimi passi, in ordine, il primo concreto e immediato
6. Decisioni prese, con il perché
7. Problemi aperti esterni (issue a monte, attese)
8. Comandi per riprendere

Procedura:

1. Se `HANDOFF.md` non esiste, chiedi prima se committarla o tenerla fuori da
   git (`echo HANDOFF.md >> .git/info/exclude`, adatto ai repository di team),
   poi creala.
2. Ricostruisci cosa è successo in questa sessione: la conversazione, i commit
   e le modifiche sopra. Verifica lo stato reale delle cose che la nota dice
   "in esecuzione" (container, servizi, processi in background, cicli
   `/loop`) invece di copiarle dalla versione precedente.
3. Se altre sessioni stanno lavorando sullo stesso progetto (controlla con
   `ListAgents`, se disponibile), la nota è condivisa: rileggila dal disco
   prima di scriverla, integra invece di sovrascrivere, e annota quale
   sessione ha in corso cosa. Non dichiarare «fermo» o «concluso» il lavoro
   di un'altra sessione senza averlo verificato.
4. Aggiorna la nota con la struttura fissa e la data di oggi. Togli ciò che
   non è più vero, non limitarti ad aggiungere. Scrivi cosa è verificato e
   cosa no; niente stati ottimistici.
5. Tienila breve: è caricata per intero a ogni avvio di sessione. Punta a
   meno di 80 righe; per i dettagli che stanno già nel repository (backlog,
   diari, specifiche, registro delle decisioni) metti il percorso del file,
   non una copia. La storia delle sessioni passate non serve: serve lo stato
   di adesso.
6. Niente segreti né dati riservati nella nota: nessuna chiave, password o
   token (si dice solo dove stanno), e, se il repository ha un remote, nessun
   nome reale di clienti, host o IP interni che il progetto tiene anonimi.
7. Se mancano informazioni che solo l'utente conosce (prossimo passo,
   decisioni, attese esterne) e non si deducono dalla sessione, chiedile con
   una sola domanda raggruppata, non una alla volta.
8. Mostra in breve cosa è cambiato nella nota (punti principali, non il file
   intero).
9. Se la nota è versionata, committala da sola, con un commit limitato a
   `HANDOFF.md` e un messaggio come "Aggiorna la nota di passaggio". Se
   l'ultimo commit è già un aggiornamento della sola nota e non è stato
   pushato, usa `git commit --amend` invece di aggiungerne un altro. Non
   committare altre modifiche in sospeso senza chiedere, e non fare push:
   segnala nella nota e nella risposta le modifiche in sospeso e i commit non
   pushati.
10. Chiudi con una riga: il prossimo passo da cui ripartire.
