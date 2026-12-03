# Spirale: deleghe e livelli di modello

Parte della procedura di `SKILL.md`. Si legge prima di lanciare un
sottoagente.

Il giudizio resta al modello della sessione; il lavoro lungo e ben delimitato
può andare a un sottoagente con un modello più economico. `progetto.md`,
sezione «Modelli per compito», dice quale modello corrisponde a ogni livello
(`economico`, `intermedio`, `principale`) e quale livello usa ogni compito;
il modello si passa nel parametro `model` dello strumento Agent. Se la
sezione manca, ogni sottoagente usa il modello della sessione.

- **Si possono delegare a un livello inferiore**: la lettura del riferimento
  (passo 3), la ricerca su internet (passo 4), la scrittura e l'esecuzione
  del prototipo (passo 5), solo dopo che il criterio è scritto in `ESITO.md`.
- **Restano a te**: la scelta della questione, `P` e `I`, il criterio, il
  verdetto, l'aggiornamento della specifica, le revisioni di coerenza e
  d'impegno. La revisione del criterio e la verifica indipendente usano un
  modello non inferiore a quello della sessione: un revisore più debole
  concorda più facilmente.
- **Delega solo il lavoro lungo.** Un sottoagente riparte senza contesto: una
  voce C, una ricerca su poche fonti, un prototipo di un solo script li fai
  tu. Ciò che può fare lo script di controllo non lo fa un modello.
- **Consegna.** Il sottoagente non ha letto questa skill: nella richiesta
  metti la domanda, i percorsi, i limiti che valgono per quel passo
  (riferimento in sola lettura, riservatezza, tetto di spesa, nulla lasciato
  in esecuzione) e che cosa deve restituire: per l'inventario `file:riga`,
  per la ricerca URL e data di ogni fonte, per il prototipo il comando unico
  e l'output reale, non riassunto. Per il prototipo riceve `ESITO.md` fino al
  criterio, che non modifica, e non assegna il verdetto.
- **Controllo a campione** prima di usare il risultato: apri due o tre
  `file:riga`, la fonte della versione o della licenza che decide la scelta,
  e riesegui il comando unico del prototipo (se la prova spende, leggi
  l'output grezzo e i log invece di ripeterla).
- **Registro.** Nel diario la riga «Deleghe» dice per ogni delega compito,
  livello ed esito: `usata` (il risultato ha retto al controllo), `corretta`
  (ne hai corretto una parte), `rifatta` (scartato e rifatto da te o da un
  livello superiore). La revisione d'impegno le conta per compito. Se dalla
  revisione precedente un compito ha due deleghe `corretta` o `rifatta`, da
  lì in poi usa per quel compito il livello superiore e proponi nella
  revisione la modifica di `progetto.md`.
