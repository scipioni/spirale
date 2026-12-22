# P-NNN — <questione>

- **Data**: AAAA-MM-GG
- **Tipo**: inventario | ricerca | prototipo | differenziale
- **Stato**: <solo se il criterio si committa prima dell'esecuzione (la change della prova): «in corso», e lo script di controllo rinvia esiti, verdetto e verifica alla chiusura; alla chiusura la riga si toglie>
- **Voce di backlog / sezione della specifica**: <rimando>

## Domanda

<una frase>

## Ipotesi e criterio di successo

<scritti PRIMA di eseguire; non si modificano dopo. Un punto ambiguo vale
nella lettura più severa.>

- Ipotesi:
- Dati di taratura: <cosa serve a stimare; per un banco generato, il seme>
- Dati di verifica: <cosa serve a controllare; un controllo sui dati di
  taratura si marca «in campione» e non conta per i traguardi; per un banco
  generato, un seme mai usato per tarare né già letto come verifica (registro
  dei semi, `semi.md`)>
- Casi ed esaminatore: <i casi di verifica sono compiti mai usati per tarare,
  oppure «stessi casi, dati nuovi»; ciò che giudica (golden, persona
  simulata, script di giudizio) è lo stesso della taratura, oppure che cosa
  cambia e quale ripetizione usa l'originale>
- Ripetizioni: <per una misura non deterministica: esecuzioni per variante e
  forbice a codice fermo, e come la traccia mostra che una correzione è
  scattata; altrimenti «una, misura deterministica»>
- Garanzie sul banco: <quelle del prodotto che la misura tocca e che il
  banco attiva; quelle non attivate vanno nella riga «Portata»>
- Prova pilota: <se la prova misura su un banco: che cosa è girato su dati a
  perdere prima di fissare il criterio, quale controllo è fallito come deve,
  la forbice di due esecuzioni uguali per una misura di tempo o di carico,
  che cosa è stato corretto; altrimenti «non richiesta»>
- Revisione del criterio: <per le prove che contano per un traguardo o una
  condizione di successo e per le voci A o con impatto 3, fatta prima di
  eseguire da un sottoagente nuovo: che cosa farebbe passare il criterio a
  torto, che cosa è stato corretto; altrimenti «non richiesta»>
- Prova del criterio: <se viene da una condizione di successo dell'utente:
  esito sulla fonte di riferimento (passa) e su un modello palesemente
  sbagliato (fallisce); altrimenti «non richiesta»>

| Punto | Soglia | Esito |
|---|---|---|
| 1 | <misura e valore che lo soddisfa> | sì \| no |

## Ricerca

| Opzione | Versione (data rilascio) | Licenza | Pro | Contro |
|---|---|---|---|---|

Fonti (URL, consultato il AAAA-MM-GG):

-

## Prototipo

Esecuzione: `<comando unico>`

Scritto ed eseguito da: agente principale | sottoagente, <modello>

Ambiente: <SO, Python, versioni esatte delle dipendenze, immagini dei container>

## Risultati

```
<output reale, accorciato ma non riscritto>
```

## Verdetto

- Verdetto prima della verifica: <scritto prima di lanciare il revisore; «—» se la verifica non è richiesta>
- Criterio reinterpretato: no | sì, come <porta il verdetto al più a `parziale`>
- Punti falliti: <per ognuno, la voce Q o il rischio accettato dall'utente>
- Portata: `piena` | limitata: <che cosa il verdetto non dimostra e la voce Q che lo chiude; per un traguardo o una condizione di successo il verdetto vale `parziale`>
- Verdetto: `confermata` (tutti i punti sì) | `smentita` | `parziale` | `non concluso` — <motivo in una frase>

## Verifica indipendente

<obbligatoria per voci con impatto 3, verdetti che rivedono una decisione D
esistente o ne fondano una a senso unico, esiti che toccano un principio, verdetti «smentita», verdetti che
aprono una voce A o spostano una change nel piano; altrimenti «non richiesta»>

- Revisore: <sottoagente, modello; per impatto 3 umano o modello di un'altra famiglia, se `progetto.md` ne indica uno>; ha ricevuto ESITO fino a «Risultati» con la colonna esito vuota, codice, output
- Verdetto del revisore: <…> — concorde | discorde
- Difetti di conteggio (numero sbagliato, script che controlla meno di quanto dichiara) e cosa è stato corretto:
- Difetti di portata (caso non provato, controllo che non può fallire, dati o casi di taratura usati come verifica, esaminatore cambiato): ripetuta la misura, oppure riga «Portata» e voce Q:

## Impatto sulla specifica

- §<n>: <modifica>
- §10: D<n> <decisione>

## Nuove questioni

-
