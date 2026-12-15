# Registro dei semi

Solo se il banco è generato da un seme. Una riga per seme e per prova, che
la skill aggiunge alla chiusura dell'iterazione. Si consulta per seme o per
prova, non si legge mai all'avvio di un'iterazione. Un seme di verifica di
cui si è letta la misura è consumato: per le prove successive vale come
taratura. Finché una prova è «in corso» il suo seme è «verifica (in corso)»;
alla chiusura diventa «verifica». Un numero è consumato per ogni generatore:
se il progetto ne ha più d'uno, la cella della prova nomina il generatore, e
un seme di verifica è nuovo in tutta la tabella. Un riuso scoperto dopo si
dichiara «verifica (riusato)» e vale come taratura. Lo script di controllo
confronta questa tabella con i «Dati di verifica» di ogni ESITO.md e segnala
un seme di verifica già elencato per un'altra prova.

<!-- Formato di una riga; l'uso è taratura, verifica, verifica (in corso) o verifica (riusato):
| 1 | verifica | P-NNN |
-->

| Seme | Uso | Prova |
|---|---|---|
