# Video promozionale di Spirale

Video tecnico per sviluppatori su Spirale, con Kamelia come caso d'uso, in particolare i suoi 99 prototipi. È fatto
col motore condiviso `promo-video` (`/lab/video-skill`, skill `~/.claude/skills/promo-video`).

```sh
PROMO="node ~/.claude/skills/promo-video/engine/promo.mjs"
node dati.mjs            # rilegge i prototipi di /lab/kamelia e scrive prototipi.json e prototipi.js
$PROMO check
$PROMO voice             # a pagamento, con cache per riga in out/voice/
$PROMO render --scale 0.5 && $PROMO sheet out/preview.mp4 --every 3
$PROMO render --final
```

## Parti

- `storyboard.json`: clip, voce, musica. Le tre riprese (`build`, `fascicolo` e, non usata, `cruscotto`) sono
  quelle di `/lab/kamelia/promo`: `out/shots/<id>` è un collegamento a `/lab/kamelia/promo/out/shots/<id>`.
  Per rigirarle vale ciò che dice `/lab/kamelia/promo/README.md` (istanza `kamelia-demo` su 7430, `hooks.mjs`
  copiato da Kamelia).
- `scenes.js`: scene a schema (gancio, giro, caso, muro, scorre, marcatori, revisori, decide, traguardi, impara).
- `dati.mjs`: verdetto di ogni prototipo, preso dalla sezione «Verdetto» del suo `ESITO.md` (prima parola tra
  confermata, parziale, smentita e inconcludente; senza sezione: inventario). Oggi: 46 confermati, 36 parziali,
  15 smentiti, 2 inventari. È il verdetto scritto per primo (di solito «prima della verifica»).
- `music/smalleye-2.mp3`: la traccia provvisoria riusata da Kamelia (ElevenLabs Music, generata per smalleye).
- `logo.svg`: spirale su gradiente verde acqua e viola.

## Da dove vengono le cifre (verificate il 2026-12-17)

| Cifra | Fonte |
|---|---|
| 131 iterazioni | `/lab/kamelia/docs/affinamento/stato.md` |
| 99 prototipi e i verdetti | `/lab/kamelia/prototipi/*/ESITO.md` (`dati.mjs`) |
| 21 giorni, 457 commit | `git log` di Kamelia (dal 27/11 al 17/12) |
| 87 change archiviate | `ls /lab/kamelia/openspec/changes/archive` |
| D1–D126, 226 KB | `stato.md` (LCA 3) e `docs/architettura.md` |
| righe della specifica e marcatori | `docs/architettura.md` (P-005, P-006, P-020, P-022, sqlite.org, Q60) |
| 25 revisioni del criterio, oltre 150 difetti bloccanti, 45 verifiche, 0 senza rilievi, 84 domande e 75 decise in giornata, 15 difetti tardivi su 20 dal banco | `docs/affinamento/efficacia-spirale-2026-12-14.md` (primi 18 giorni; a schermo è detto) |
| P-021 72/72, 3 su 3 con Haiku | `prototipi/021-prova-llm-reale/ESITO.md`, «Verdetto» |
| P-086 0 su 18, 1530 tabelle, 22 697 colonne; il banco aveva 6 tabelle | `prototipi/086-esplorazione-su-scala/ESITO.md` e il rapporto sull'efficacia |
| P-074 1 su 3, dopo IOC | `prototipi/074-prova-ui/ESITO.md`, README di Spirale |
| date dei traguardi | `stato.md` e `git log` (LCA proposto il 27/11, piano e via al codice il 28/11) |
| versioni del metodo | README di Spirale, «What the first projects taught» |

Le ipotesi barrate della prima scena sono le domande smentite da P-007, P-010, P-034 e P-086, riscritte in breve.

## Versione finale

| Scena | Durata | Cosa mostra |
|---|---|---|
| gancio | 8 s | una specifica scritta alla scrivania: quattro ipotesi su sei sono false |
| frase | 3,4 s | «Prima la prova. Poi la decisione.» |
| titolo | 4,8 s | Spirale, progettare per evidenze |
| giro | 15,5 s | i cinque passi di un'iterazione, il contatore fino a 131 |
| caso | 10,4 s | Kamelia, la sua architettura, 21 giorni, 457 commit, 131 iterazioni, 99 prototipi, 87 change |
| muro | 15,5 s | i 99 prototipi colorati per verdetto, poi in evidenza gli smentiti |
| scorre | 20 s | i 99 nomi che scorrono; P-021, P-086, P-074 |
| marcatori | 8,5 s | righe vere della specifica con i loro marcatori |
| revisori | 13,5 s | revisore del criterio prima della prova, verifica indipendente dopo |
| decide | 8,5 s | che cosa decide l'agente e che cosa la persona |
| traguardi | 10 s | LCO, LCA, IOC, fase 2, OpenSpec |
| build | 16,5 s | ripresa di Kamelia: un KPI dal dialogo alla procedura |
| fascicolo | 10 s | ripresa di Kamelia: casi, golden, spiegazione |
| impara | 11,5 s | 15 difetti tardivi su 20 dal banco; le versioni del metodo |
| chiusura | 7 s | Spirale, «Prima la prova, poi la decisione.» |
