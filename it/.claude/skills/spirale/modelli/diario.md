# Diario dell'affinamento

Una voce per iterazione o per evento, in coda. Non si riscrivono le voci
precedenti. Un evento non incrementa il contatore delle iterazioni. Una voce
è di poche righe, entro 1500 caratteri: il dettaglio di una prova resta in
`ESITO.md`, quello di una change nel suo design archiviato, e la voce vi
rimanda. Questo file tiene le ultime voci; le più vecchie stanno in
`diario/AAAA-MM.md`, spostate lì senza modifiche da `archivia-diario.py` a
ogni revisione di coerenza, e si consultano per ID, mai per intero.

<!-- Formato:
## AAAA-MM-GG · iterazione N · P-NNN <questione>
- Tipo / verdetto:
- Specifica: <sezione → modifica>, una riga ciascuna
- Deleghe: <compito → livello: usata | corretta | rifatta>, se ce ne sono
- Prossima voce consigliata:

Evento (decisione dell'utente, conferma di una revisione, archiviazione di
una change, correzione del piano). Le etichette sono fisse: lo script di
controllo conta le change archiviate dal titolo «change N `nome` archiviata»:
## AAAA-MM-GG · evento · <cosa: U-n deciso, R<NN> confermata, change N `nome` archiviata, piano corretto>
- Tocca: <P, D, prove>
- Aggiornati: <D, U, piano, specifica con il suo marcatore>, una riga ciascuno
- Provvisorie implementate: <U-n ancora aperte le cui scelte provvisorie la change ha realizzato>, per una change archiviata
- Voci chiuse per annotazione: <Q-n: perché>, se ce ne sono
-->
