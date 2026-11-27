# Criteri per le scelte tecnologiche

Obiettivo: la soluzione **più semplice che regge**, con tecnologie **attuali e
mantenute**. In caso di dubbio vince la semplicità.

## Filtri (scartano un'opzione)

- Licenza non open source o incompatibile con la distribuzione presso i clienti
  (preferite MIT, Apache-2.0, BSD, MPL; attenzione a SSPL, BSL, AGPL per
  componenti incorporati).
- Progetto non mantenuto: nessun rilascio negli ultimi 12 mesi o issue critiche
  ignorate.
- Richiede un servizio di terzi non ospitabile in proprio.
- Contrasta con un principio della specifica.

## Ordine di preferenza (a parità di risultato)

1. **Nessun componente nuovo**: risolvere con ciò che la specifica già usa.
2. **Dichiarativo prima del codice**: SQL o configurazione validata da schema
   prima di Python.
3. **Libreria prima di servizio**: un processo in meno da installare e sorvegliare.
4. **Standard aperti**: Parquet, Arrow, SQL, OpenTelemetry, MCP, OCI.
5. **Ecosistema Python moderno**: `uv`, Python stabile corrente, tipizzazione,
   Pydantic v2, `ruff`.
6. **Maturità adeguata**: preferisci la versione stabile più recente; una
   tecnologia giovane è ammessa se il prototipo la prova sul caso reale e
   l'alternativa matura costa molta più complessità. Annota il rischio.

## Come decidere

1. Al massimo 3 candidati, sempre incluso «non aggiungere nulla» quando ha senso.
2. Tabella: semplicità (componenti, righe di configurazione), copertura del
   requisito, maturità, manutenzione, licenza, rischio di vincolo.
3. Se la differenza tra i primi due dipende da un comportamento non documentato,
   **prova con un prototipo** invece di scegliere sulla carta.
4. Scrivi la decisione in una frase con il perché e cosa la farebbe rivedere.

## Segnali d'allarme

- La soluzione richiede più spiegazione del problema che risolve.
- Serve un orchestratore, una coda o un cluster per un problema da un processo.
- Si aggiunge un'astrazione «per il futuro» senza un caso nel banco di prova.
