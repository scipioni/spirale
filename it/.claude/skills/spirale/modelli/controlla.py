#!/usr/bin/env python3
"""Controllo meccanico dei file della spirale: stato, diario, specifica, ESITO.md e piano delle change.

Solo lettura e solo libreria standard (Python 3.10+). Si lancia dalla radice del progetto:

    python3 ~/.claude/skills/spirale/modelli/controlla.py [--radice DIR] [--specifica FILE]
        [--affinamento DIR] [--prototipi DIR] [--prototipi-da N] [--diario-da AAAA-MM-GG] [--progetto FILE]
        [--tetto-da AAAA-MM-GG] [--contesto [ID ...]]

Il diario è diario.md più i file per mese diario/AAAA-MM.md, dove archivia-diario.py sposta le voci più
vecchie: iterazioni, eventi e change archiviate si contano su tutti, in ordine.
--contesto stampa ciò che serve per cominciare un'iterazione, al posto della lettura dei file interi, e non
esegue controlli: senza ID i contatori, i traguardi, le voci aperte per priorità, le domande non decise, le
change non archiviate e le ultime voci del diario; con gli ID (Q12 D7 U3 CS2 P-041) ogni riga che li cita in
stato, archivio e specifica e le voci del diario che li citano, ciascuna con file:riga.
Senza ID comincia con una riga «da leggere: <file>» con le parti della skill da leggere ora: dopo-lca.md se LCA è
confermato (LCA 5 a «sì» nei traguardi), revisioni.md se la revisione di coerenza è dovuta o una revisione
d'impegno aspetta la conferma, due-modi.md e sessioni.md se il profilo di progetto.md (--progetto) li dichiara.
Una riga del profilo a «no» spegne la caratteristica; ogni altro valore, o la sezione «Profilo» assente, vale sì.
Senza ID chiude con una riga «STOP: <motivi>» ed esce con 3 quando i file mostrano un motivo per fermare il
ciclo: criteri LCA 1-4 soddisfatti e LCA non confermato; nessuna voce aperta o in corso e nessuna change da
costruire; tre iterazioni di fila senza progressi; una revisione d'impegno dovuta mentre la «proposta LCA» o due
revisioni aspettano la conferma dell'utente. L'harness traduce l'uscita 3 nel suo modo di fermarsi (progetto.md,
«Harness»).

Errori (uscita 1): un controllo non eseguito (ha sollevato un'eccezione, oppure un file della spirale esiste e non
si legge, o manca mentre gli altri ci sono): un controllo non eseguito non deve sembrare un controllo passato; riga
«Iterazioni eseguite: N» assente o contatore delle iterazioni diverso dalle voci di iterazione del diario; voce «evento» senza
«Tocca:»; [da verificare] senza una voce Q aperta o un rischio accettato vicino; D o Q citata che non esiste;
D del registro senza copertura riconoscibile; condizione di successo CS-n senza misura né voce che la copra o,
con il piano delle change, senza una change che la misuri sul prodotto, un rischio accettato o una voce
tracciata di un incremento che la porti (prima del LCA dell'incremento le sue change non sono nel piano);
ESITO.md senza punti del criterio, senza esito di un punto, senza verdetto o, con la verifica indipendente,
senza «Verdetto prima della verifica» o senza la riga «Portata»; seme di verifica di un ESITO.md usato anche
per tarare, assente dal registro dei semi (semi.md accanto a stato.md o, se quel file non c'è, la sezione
«Registro dei semi» di progetto.md) o già usato da una prova precedente; seme di verifica
che il registro dei semi elenca già per un'altra prova, anche con un altro generatore, se l'uso non lo dichiara
«verifica (riusato)»; ESITO.md che
dichiara «Stato: in corso» (criterio scritto, esecuzione non conclusa: esiti, verdetto, verifica e registro
dei semi si controllano alla chiusura) ma ha già un esito di un punto o un verdetto, o con il seme nel registro
con un uso diverso da «verifica (in corso)»; ESITO.md concluso con il seme ancora «verifica (in corso)»; rischio accettato senza data o citato senza la sezione «Rischi
accettati»; voce Q chiusa come rischio accettato ma assente da quella sezione; contatore delle change
archiviate diverso dal diario, oppure revisione di coerenza scaduta (più di cinque change archiviate dall'ultima);
piano delle change incoerente (D non coperta né rinviata, D o Q inesistente, dipendenza verso una change che
non viene prima, change archiviata che dipende da una non archiviata, voce Q aperta assegnata solo a change
archiviate, voce aperta, in qualunque sezione di stato.md, con il cancello su una change archiviata o
inesistente, cartella di una change
presente ma «da fare» nel piano, stato sconosciuto).
Avvisi: change non archiviata con più di cinque voci Q aperte,
stato.md con più di 25 KB di testo che si può accorciare (storia, voci chiuse, domande decise, testi di contorno:
le righe delle voci non chiuse, delle domande non decise e delle change non archiviate non contano; con le due
sezioni più grandi) o con voci chiuse e domande decise da archiviare, diario.md oltre 30 KB (le voci più
vecchie vanno in diario/ con archivia-diario.py), voci di diario.md oltre 1500 caratteri (datate da
--tetto-da in poi o, se manca, da --diario-da in poi), file versionati oltre 500 KB sotto i prototipi o le
change (uscite grezze: letti da git, saltati fuori da un repository), voci di diario né iterazione né
evento, revisione di coerenza dovuta alla quinta change archiviata o superata per numero di iterazioni, voce A
aperta senza cancello, change «in corso» senza cartella o archiviata con task da completare, più revisioni
d'impegno in attesa, voci aperte in stato-archivio.md.
Limiti della lettura: un cancello è la frase «prima della change N» (anche «N, M e K») nella riga di una voce,
quindi una prosa che usa le stesse parole per altro è letta come cancello; l'uso di un seme è la prima parola
della sua cella («verifica», «taratura»); un riuso dichiarato «verifica (riusato)» è elencato, non confrontato
con il suo ESITO.md; una domanda U conta come decisa quando la sua riga ha la parola «decisa» o «deciso».
La parte di giudizio (una change che usa ciò che nasce in una successiva, la qualità delle evidenze) resta
alla revisione di coerenza.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

STATI_Q = ("non conclusa", "in corso", "aperta", "chiusa", "bloccata", "rinviata")
Q_APERTE = ("aperta", "in corso", "bloccata", "non conclusa")
Q_TRACCIATE = Q_APERTE + ("rinviata",)  # una voce rinviata con il motivo tiene traccia dell'incertezza
STATI_CHANGE = ("da fare", "in corso", "archiviata", "rinviata")
STATO_MAX = 25_000  # byte di ciò che in stato.md si può accorciare (le righe di voci aperte, domande aperte e piano non contano)
CHIUSE_MAX = 30  # righe Q chiuse che possono restare in stato.md
U_DECISE_MAX = 10  # domande U decise che possono restare in stato.md
REVISIONE_CHANGE = 5  # change archiviate dall'ultima revisione di coerenza che la rendono dovuta
VOCI_MAX = 5  # voci Q aperte che una change non archiviata può raccogliere prima di essere divisa
DIARIO_MAX = 30_000  # byte di diario.md prima che le voci più vecchie passino in diario/AAAA-MM.md
VOCE_MAX = 1_500  # caratteri di una voce del diario: il dettaglio resta in ESITO.md o nel design archiviato
PESANTE_MAX = 500_000  # byte di un file versionato sotto i prototipi o le change: oltre, è un'uscita grezza

errori: list[str] = []
avvisi: list[str] = []
info: list[str] = []


def leggi(percorso: Path, cosa: str, serve: bool = False) -> str | None:
    """Un file che esiste e non si legge è un errore: i controlli che lo leggono non sono girati, e un controllo
    non eseguito non deve sembrare un controllo passato. Un file assente è un errore solo se serve (gli altri file
    della spirale esistono), altrimenti un avviso."""
    try:
        testo = percorso.read_text(encoding="utf-8", errors="replace")
    except FileNotFoundError:
        if serve:
            errori.append(f"{cosa}: {percorso} non trovato: i controlli che lo leggono non sono girati")
        else:
            avvisi.append(f"{cosa}: {percorso} non trovato")
        return None
    except OSError as e:
        errori.append(f"{cosa}: {percorso} non leggibile ({e}): i controlli che lo leggono non sono girati")
        return None
    return re.sub(r"<!--.*?-->", "", testo, flags=re.S)  # i formati nei commenti dei modelli non contano


def pulisci(cella: str) -> str:
    return re.sub(r"[*\x60]", "", cella).strip()


def celle(riga: str) -> list[str]:
    return [c.strip() for c in riga.strip().strip("|").split("|")]


def sezioni(testo: str, livello: str = "## ") -> dict[str, str]:
    """Titolo (senza i cancelletti) -> corpo, per i titoli del livello dato."""
    out, titolo, corpo = {}, "", []
    for riga in testo.splitlines():
        if riga.startswith(livello):
            out[titolo] = "\n".join(corpo)
            titolo, corpo = riga[len(livello):].strip(), []
        else:
            corpo.append(riga)
    out[titolo] = "\n".join(corpo)
    return out


def sezione(testo: str, inizio: str) -> str | None:
    for titolo, corpo in sezioni(testo).items():
        if titolo.lower().startswith(inizio.lower()):
            return corpo
    return None


def tabella(corpo: str) -> tuple[list[str], list[list[str]]]:
    """Prima tabella del testo: intestazione e righe (senza la riga dei trattini)."""
    righe = [r for r in corpo.splitlines() if r.lstrip().startswith("|")]
    if not righe:
        return [], []
    testa = [pulisci(c).lower() for c in celle(righe[0])]
    corpo_t = [celle(r) for r in righe[1:] if not re.fullmatch(r"[\s|:\-–]*", r)]
    return testa, corpo_t


def espandi(testo: str, lettera: str) -> set[str]:
    """Identificativi citati, con gli intervalli: «D53-D56», «D1–D4», «Q66-69»."""
    trovati = set()
    for a, b in re.findall(rf"\b{lettera}(\d+)\s*[–-]\s*{lettera}?(\d+)\b", testo):
        if int(a) <= int(b) <= int(a) + 200:
            trovati |= {f"{lettera}{n}" for n in range(int(a), int(b) + 1)}
    trovati |= set(re.findall(rf"\b{lettera}\d+\b", testo))
    return trovati


def num(ident: str) -> int:
    m = re.search(r"\d+", ident)
    return int(m.group()) if m else 0


def stato_q(cs: list[str]) -> str | None:
    for c in cs[2:]:
        c = pulisci(c).lower()
        for s in STATI_Q:
            if c == s or re.match(rf"{s}\b[\s:(;,—-]", c):
                return s
    return None


def voci_q(testo: str) -> dict[str, str]:
    out = {}
    for riga in testo.splitlines():
        m = re.match(r"\|\s*\**(Q\d+)\**\s*\|", riga)
        if m:
            out[m.group(1)] = stato_q(celle(riga)) or "?"
    return out


def righe_q(testo: str) -> list[tuple[str, list[str]]]:
    return [(m.group(1), celle(riga)) for riga in testo.splitlines()
            if (m := re.match(r"\|\s*\**(Q\d+)\**\s*\|", riga))]


def priorita(cs: list[str]) -> str:
    """A, B o C: la prima cella, dopo la questione, che inizia con la lettera (colonna «Pri.» di ogni tabella Q)."""
    for c in cs[2:]:
        if re.match(r"[ABC]\b", pulisci(c).upper()):
            return pulisci(c).upper()[0]
    return ""


def riferimenti_change(testo: str) -> list[str]:
    """Numeri (anche con una lettera davanti) e nomi tra apici inversi in un testo: «17», «C8», «`prova-completa`», «12 e 13»."""
    return [m.group(1) or m.group(0) for m in re.finditer(r"[A-Za-z]?\d+|`([^\x60]+)`", testo)]


# ---------------------------------------------------------------- controlli


def voci_diario(testo: str) -> list[tuple[str, str]]:
    """Voci del diario in ordine: titolo (senza i cancelletti) e testo intero, titolo compreso."""
    out: list[list[str]] = []
    for riga in testo.splitlines():
        if riga.startswith("## "):
            out.append([riga[3:].strip(), riga])
        elif out:
            out[-1][1] += "\n" + riga
    return [(t, v.rstrip()) for t, v in out]


def controlla_diario(stato: str, diario: str, da: str = "", corrente: str | None = None, tetto_da: str | None = None) -> None:
    """diario: i file per mese e diario.md, in ordine; corrente: il solo diario.md, la parte che si legge;
    da: le voci datate prima hanno il formato di allora; tetto_da: lo stesso per la loro lunghezza."""
    tetto_da = da if tetto_da is None else tetto_da
    if corrente is not None:
        peso = len(corrente.encode("utf-8"))
        if peso > DIARIO_MAX:
            avvisi.append(f"diario.md: {peso / 1000:.0f} KB, oltre {DIARIO_MAX // 1000}: sposta le voci più vecchie in "
                          f"diario/AAAA-MM.md con archivia-diario.py (spostate senza modifiche, restano contate)")
        lunghe = [(t, len(v)) for t, v in voci_diario(corrente)
                  if len(v) > VOCE_MAX and ((data := re.match(r"\d{4}-\d{2}-\d{2}", t)) is None or data.group() >= tetto_da)]
        if lunghe:
            avvisi.append(f"diario.md: {len(lunghe)} voci oltre {VOCE_MAX} caratteri, es. «{lunghe[-1][0][:60]}» "
                          f"({lunghe[-1][1]}): una voce è di poche righe che rimandano a ESITO.md o al design archiviato")
    m = re.search(r"Iterazioni eseguite:\s*\**(\d+)", stato)
    if not m:
        errori.append("stato.md: riga «Iterazioni eseguite: N» non trovata: il contatore delle iterazioni non si controlla")
    titoli = [t for t in diario.splitlines() if t.startswith("## ")]
    iterazioni, eventi, altre = [], 0, []
    for t in titoli:
        it = re.search(r"·\s*iterazione\s+(\d+)\b", t)
        if it:
            iterazioni.append(int(it.group(1)))
        elif re.search(r"·\s*evento\b", t):
            eventi += 1
        elif (data := re.match(r"## (\d{4}-\d{2}-\d{2})", t)) is None or data.group(1) >= da:
            altre.append(t[3:].strip())  # le voci prima di --diario-da hanno il formato di allora
    if m and int(m.group(1)) != len(iterazioni):
        errori.append(f"stato.md conta {m.group(1)} iterazioni, il diario ne ha {len(iterazioni)} voci")
    doppie = sorted({n for n in iterazioni if iterazioni.count(n) > 1})
    if doppie:
        avvisi.append(f"diario: iterazioni con più voci: {', '.join(map(str, doppie))}")
    if iterazioni and sorted(set(iterazioni)) != list(range(1, max(iterazioni) + 1)):
        mancanti = sorted(set(range(1, max(iterazioni) + 1)) - set(iterazioni))
        if mancanti:
            avvisi.append(f"diario: iterazioni senza voce: {', '.join(map(str, mancanti))}")
    if altre:
        avvisi.append(f"diario: {len(altre)} voci né «iterazione N» né «evento» (formato vecchio?), "
                      f"es. «{altre[0][:80]}»")
    for titolo, testo in voci_diario(diario):  # una per una: due voci possono avere lo stesso titolo
        if re.search(r"·\s*evento\b", titolo) and not re.search(r"Tocca\s*:", testo.partition("\n")[2]):
            errori.append(f"diario: evento senza «Tocca: …»: «{titolo[:80]}»")
    ultima = max((i for i, t in enumerate(titoli) if "revisione di coerenza" in t.lower()), default=-1)
    # «evento · change N `nome` archiviata» (modello dal 1.2) oppure il formato precedente «change N `nome` archiviata»;
    # N può avere una lettera davanti («change C8»); «non archiviata» non conta
    archiviate = sum(1 for t in titoli[ultima + 1:]
                     if "archiviat" in t.lower() and not re.search(r"\bnon\s+archiviat", t, re.I)
                     and re.search(r"change\s+[A-Za-z]?\d+", t, re.I))
    contatore = re.search(r"Change archiviate dall'ultima revisione di coerenza:\s*\**(\d+)", stato)
    if contatore and int(contatore.group(1)) != archiviate:
        errori.append(f"stato.md conta {contatore.group(1)} change archiviate dall'ultima revisione di coerenza, "
                      f"il diario ne ha {archiviate}")
    if archiviate > REVISIONE_CHANGE:
        errori.append(f"revisione di coerenza scaduta: {archiviate} change archiviate dall'ultima revisione "
                      f"(era dovuta alla quinta)")
    elif archiviate >= REVISIONE_CHANGE:
        avvisi.append(f"revisione di coerenza scaduta: {archiviate} change archiviate dall'ultima revisione; "
                      f"la prossima azione è la revisione, prima di proporre altre change")
    info.append(f"diario: {len(iterazioni)} iterazioni, {eventi} eventi")


ORDINALI = ("prima", "seconda", "terza", "quarta", "quinta", "sesta", "settima", "ottava", "nona", "decima")


def controlla_soglia(nome: str, testo: str) -> None:
    """Un testo copiato dai modelli di una versione precedente conserva la soglia di allora dopo l'aggiornamento della
    skill, e l'agente segue ciò che legge lì, non ciò che applica questo script."""
    dovuta = ORDINALI[REVISIONE_CHANGE - 1]
    dette = {m.group(1).lower() for m in re.finditer(r"\balla\s+(\w+)\s+(?:change\s+archiviata|la\s+revisione)", testo, re.I)}
    if vecchie := [o for o in ORDINALI if o in dette and o != dovuta]:
        avvisi.append(f"{nome}: la revisione di coerenza risulta dovuta alla {', '.join(vecchie)} change archiviata, per la "
                      f"skill è la {dovuta}: testo di una versione precedente, allinealo al modello")


def controlla_revisioni(stato: str, dir_rev: Path) -> None:
    m = re.search(r"Iterazioni eseguite:\s*\**(\d+)", stato)
    p = re.search(r"Prossima revisione di coerenza:[^\n]*?iterazione\s+(\d+)", stato)
    if m and p and int(m.group(1)) > int(p.group(1)):
        avvisi.append(f"revisione di coerenza scaduta: prevista all'iterazione {p.group(1)}, "
                      f"eseguite {m.group(1)}")
    if not dir_rev.is_dir():
        return
    numeri = sorted(num(f.stem) for f in dir_rev.glob("R*.md"))
    c = re.search(r"Ultima revisione d'impegno confermata:\s*\**R?(\d+)", stato)
    if numeri and c:
        attesa = [n for n in numeri if n > int(c.group(1))]
        if len(attesa) > 1:
            avvisi.append(f"più revisioni d'impegno in attesa: {', '.join(f'R{n:02d}' for n in attesa)}")


def controlla_rischi(stato: str) -> set[str]:
    """Rischi accettati; restituisce le voci (Q, U) che citano."""
    corpo = sezione(stato, "Rischi accettati")
    if corpo is None:
        _, righe = tabella(sezione(stato, "Traguardi") or "")
        if any(re.search(r"rischi[oi] accettat", r[-1], re.I) for r in righe):  # solo la colonna dello stato
            errori.append("stato.md: i traguardi citano un rischio accettato ma manca la sezione «Rischi accettati»")
        else:
            avvisi.append("stato.md: sezione «Rischi accettati» assente (modello vecchio?)")
        return set()
    testa, righe = tabella(corpo)
    col = next((i for i, h in enumerate(testa) if "accettato" in h), len(testa) - 1)
    citati = set()
    for r in righe:
        if not any(pulisci(c) for c in r):
            continue
        data = pulisci(r[col]) if col < len(r) else ""
        if not re.search(r"\d{4}-\d{2}-\d{2}", data):
            errori.append(f"rischio accettato senza data della risposta dell'utente: «{pulisci(r[0])[:80]}»")
        citati |= set(re.findall(r"\b[QU]\d+\b", " ".join(r)))
    info.append(f"rischi accettati: {sum(1 for r in righe if any(pulisci(c) for c in r))}")
    return citati


def accorciabile(stato: str) -> str:
    """stato.md senza le righe che non si accorciano mai per stare sotto la soglia: voci Q non chiuse, domande U
    non decise, righe del piano delle change non archiviate. Resta ciò che è storia, voci chiuse, domande decise
    e testi di contorno."""
    out, piano = [], False
    for riga in stato.splitlines():
        if riga.startswith("## "):
            piano = riga[3:].strip().lower().startswith("implementazione")
        elif riga.lstrip().startswith("|"):
            cs = celle(riga)
            if re.match(r"\|\s*\**Q\d+\**\s*\|", riga):
                if stato_q(cs) != "chiusa":
                    continue
            elif re.match(r"\|\s*\**U\d+", riga):
                if not re.search(r"\bdeci[ds]", riga, re.I):
                    continue
            elif (piano and re.fullmatch(r"[A-Za-z]?\d+", pulisci(cs[0]))
                  and not any(pulisci(c).lower().startswith("archiviat") for c in cs[2:])):
                continue
        out.append(riga)
    return "\n".join(out)


def controlla_backlog(stato: str, archivio: str | None) -> dict[str, str]:
    q = voci_q(stato)
    corto = accorciabile(stato)
    totale, kb = len(stato.encode("utf-8")) / 1000, len(corto.encode("utf-8")) / 1000
    if kb > STATO_MAX / 1000:
        pesi = sorted(((len(b.encode("utf-8")), h) for h, b in sezioni(corto).items() if h), reverse=True)[:2]
        maggiori = ", ".join(f"«{h}» {n / 1000:.0f} KB" for n, h in pesi)
        avvisi.append(f"stato.md: {kb:.0f} KB di testo che si può accorciare, oltre {STATO_MAX // 1000} (il file ne ha "
                      f"{totale:.0f}: le righe delle voci non chiuse, delle domande non decise e delle change non "
                      f"archiviate non contano; sezioni più grandi: {maggiori}): le voci chiuse e "
                      f"le domande decise passano in stato-archivio.md, poi ciò che è storia (righe delle change "
                      f"archiviate, traguardi raggiunti); il testo di una voce aperta non si accorcia")
    chiuse = sorted((k for k, s in q.items() if s == "chiusa"), key=num)
    if len(chiuse) > CHIUSE_MAX:
        avvisi.append(f"stato.md: {len(chiuse)} voci chiuse ancora nel file (da {chiuse[0]} a {chiuse[-1]}): "
                      f"passano in stato-archivio.md")
    decise = sum(1 for riga in stato.splitlines()
                 if re.match(r"\|\s*\**U\d+", riga) and re.search(r"\bdeci[ds]", riga, re.I))
    if decise > U_DECISE_MAX:
        avvisi.append(f"stato.md: {decise} domande U decise ancora nel file: passano in stato-archivio.md")
    if archivio is not None:
        qa = voci_q(archivio)
        doppie = sorted(set(qa) & set(q), key=num)
        if doppie:
            avvisi.append(f"voci sia in stato.md sia in stato-archivio.md: {', '.join(doppie)}")
        aperte = sorted((k for k, s in qa.items() if s in Q_APERTE), key=num)
        if aperte:
            avvisi.append(f"stato-archivio.md contiene voci non chiuse: {', '.join(aperte)}")
        q = {**qa, **q}
    ignote = sorted((k for k, s in q.items() if s == "?"), key=num)
    if ignote:
        avvisi.append(f"stato della voce non riconosciuto: {', '.join(ignote[:12])}")
    return q


def registro_d(spec: str) -> dict[str, str]:
    return {m.group(1): riga for riga in spec.splitlines()
            if (m := re.match(r"\|\s*\**(D\d+)\**\s*\|", riga))}


COPERTURA = re.compile(
    r"P-\d+|\bP\d+\b|principi[oi]|\bU\d+|utente|https?://|fonte|documentat|verificat|change|\x60[a-z0-9]+(-[a-z0-9]+)+\x60|"
    r"prototip|\[documentato|\[verificato", re.I)


INIZIO = re.compile(r"\s*([-*+]|\d+\.)\s|\s*#|\s*\|")  # inizio di una voce d'elenco, titolo o tabella


def controlla_specifica(spec: str, q: dict[str, str], d: dict[str, str], rischi_voci: set[str]) -> None:
    righe = spec.splitlines()
    for i, riga in enumerate(righe):
        if "[da verificare]" not in riga or riga.lstrip().startswith(">"):
            continue
        # vicino = la riga di tabella, o la voce d'elenco o il paragrafo che la contiene
        a = b = i
        if not riga.lstrip().startswith("|"):
            while a > 0 and righe[a - 1].strip() and not INIZIO.match(righe[a]):
                a -= 1
            while b + 1 < len(righe) and righe[b + 1].strip() and not INIZIO.match(righe[b + 1]):
                b += 1
        vicino = "\n".join(righe[a:b + 1])
        citate = espandi(vicino, "Q")
        if any(q.get(x) in Q_TRACCIATE for x in citate):
            continue
        if re.search(r"rischi[oi] accettat", vicino, re.I) or (rischi_voci & (citate | espandi(vicino, "U"))):
            continue
        dove = f"specifica, riga {i + 1}"
        if citate:
            stati = ", ".join(f"{x} {q.get(x, 'inesistente')}" for x in sorted(citate, key=num))
            errori.append(f"{dove}: [da verificare] con voci non aperte ({stati})")
        else:
            errori.append(f"{dove}: [da verificare] senza voce Q né rischio accettato vicino")
    for ident, riga in d.items():
        perche = " ".join(celle(riga)[1:])
        if not COPERTURA.search(perche):
            errori.append(f"{ident}: nessuna copertura riconoscibile (P-NNN, fonte, decisione dell'utente, change)")


def controlla_citazioni(nome: str, testo: str, q: dict[str, str], d: dict[str, str]) -> None:
    if d:
        for x in sorted(espandi(testo, "D") - set(d), key=num):
            errori.append(f"{nome}: cita {x}, che non è nel registro delle decisioni")
    if q:
        for x in sorted(espandi(testo, "Q") - set(q), key=num):
            errori.append(f"{nome}: cita {x}, che non è né nel backlog né in stato-archivio.md")


def controlla_condizioni(spec: str, stato: str, q: dict[str, str]) -> None:
    """Condizioni di successo numerate (CS-n): ognuna ha la misura nella sua riga, oppure una voce tracciata che la copre."""
    condizioni = [(m.group(1), celle(riga)) for riga in spec.splitlines()
                  if (m := re.match(r"\|\s*\**(CS\d+)\**\s*\|", riga))]
    righe = righe_q(stato)
    domande = [riga for riga in stato.splitlines() if re.match(r"\|\s*\**U\d+", riga)]
    rischi = sezione(stato, "Rischi accettati") or ""
    for ident, cs in condizioni:
        misura = pulisci(" ".join(cs[3:])) if len(cs) > 3 else ""
        if misura and not misura.startswith("<"):
            continue
        coperta = (any(ident in " ".join(c) and q.get(x) in Q_TRACCIATE for x, c in righe)
                   or any(ident in riga for riga in domande) or ident in rischi)
        if not coperta:
            errori.append(f"{ident}: condizione di successo senza misura nella specifica né voce Q, domanda U "
                          f"o rischio accettato che la copra")
    if condizioni:
        info.append(f"condizioni di successo: {len(condizioni)}")


def controlla_rischi_voci(stato: str, rischi: set[str]) -> None:
    """Una voce Q chiusa come rischio accettato è citata nella sezione «Rischi accettati»."""
    for ident, cs in righe_q(stato):
        if re.search(r"rischi[oi] accettat", " ".join(cs[2:]), re.I) and ident not in rischi:
            errori.append(f"{ident}: chiusa come rischio accettato ma non è citata in «Rischi accettati»")


SEMI = re.compile(r"\bsem[ei](?:\s+di\s+(?:verifica|taratura))?\s*=?\s*(\d+(?:\s*(?:,|e)\s*\d+)*)", re.I)


def semi(testo: str) -> set[str]:
    return {n for gruppo in SEMI.findall(testo) for n in re.findall(r"\d+", gruppo)}


def corpo_registro(aff: Path, progetto_p: Path) -> tuple[str | None, str]:
    """Testo del registro dei semi e file in cui sta: semi.md accanto a stato.md o, se manca, la sezione di
    progetto.md (un progetto che non ha spostato il registro)."""
    progetto = progetto_p.read_text(encoding="utf-8", errors="replace") if progetto_p.is_file() else ""
    vecchio = sezione(progetto, "Registro dei semi")
    suo = aff / "semi.md"
    if not suo.is_file():
        return vecchio, progetto_p.name
    if vecchio is not None:
        avvisi.append(f"registro dei semi: si legge {suo.name} e non la sezione «Registro dei semi» di {progetto_p.name}: "
                      f"sposta le sue righe in {suo.name} e togli la sezione")
    # il formato nel commento del modello non conta
    return re.sub(r"<!--.*?-->", "", suo.read_text(encoding="utf-8", errors="replace"), flags=re.S), suo.name


def registro_semi(corpo: str | None) -> list[tuple[str, str, set[int]]] | None:
    """Righe del registro dei semi: seme, uso, numeri delle prove P-NNN."""
    if corpo is None:
        return None
    return [(s, uso, {int(n) for n in re.findall(r"P-0*(\d+)", prova)}) for semi_riga, uso, prova in righe_registro(corpo)
            for s in semi_riga]


def righe_registro(corpo: str) -> list[tuple[list[str], str, str]]:
    """Righe del registro dei semi: semi della cella, uso, prova; le colonne si trovano dall'intestazione."""
    testa, righe = tabella(corpo)

    def col(nome: str, ripiego: int) -> int:
        return next((i for i, t in enumerate(testa) if t.startswith(nome)), ripiego)

    c_seme, c_uso, c_prova = col("sem", 0), col("uso", 1), col("prova", 2)
    return [(re.findall(r"\d+", re.sub(r"\(.*?\)", "", pulisci(r[c_seme]))), pulisci(r[c_uso]).lower(), pulisci(r[c_prova]))
            for r in righe if len(r) > max(c_seme, c_uso, c_prova)]


def chiavi_prova(prova: str) -> set[str]:
    """Ciò che identifica la prova di una riga del registro: i suoi P-NNN e i numeri delle change, o il testo."""
    testo = prova.split("(")[0].strip() or prova  # ciò che le parentesi aggiungono (il generatore, una nota) non è la prova
    chiavi = {f"P{int(n)}" for n in re.findall(r"P-0*(\d+)", testo)}
    chiavi |= {f"C{int(n)}" for n in re.findall(r"\bchange\s+[A-Za-z]?(\d+)", testo, re.I)}  # «change 8» è «C8»
    return chiavi or {testo.strip().lower()}


def controlla_registro_semi(corpo: str | None) -> None:
    """Un seme di verifica è nuovo in tutto il registro: il numero è consumato per ogni generatore."""
    if corpo is None:
        return
    visti: dict[str, list[tuple[set[str], str, str]]] = {}
    dichiarati: list[str] = []
    for semi_riga, uso, prova in righe_registro(corpo):
        chiavi = chiavi_prova(prova)
        for s in semi_riga:
            # la stessa prova può elencare due volte il suo seme di verifica (una ripetizione); ogni altra riga consuma il numero
            prima = [testo for k, u, testo in visti.get(s, []) if not (k == chiavi and u.startswith("verifica"))]
            if uso.startswith("verifica") and prima:
                if re.search(r"\briusat[oa]\b", uso):
                    dichiarati.append(s)
                else:
                    errori.append(f"registro dei semi: il seme {s} è di verifica per «{prova[:60]}» ma il registro lo ha già "
                                  f"per «{prima[0][:60]}»: un seme di verifica è nuovo per ogni prova, anche con un altro "
                                  f"generatore; prendine uno nuovo, o dichiara l'uso «verifica (riusato)», che vale "
                                  f"come taratura")
            visti.setdefault(s, []).append((chiavi, uso, prova))
    info.append(f"registro dei semi: {len(visti)} semi"
                + (f", riusi dichiarati (valgono come taratura): {', '.join(dichiarati)}" if dichiarati else ""))


def voce_elenco(corpo: str, inizio: str) -> str:
    """Testo della voce d'elenco che comincia con l'etichetta data, fino alla voce successiva."""
    for voce in re.split(r"\n(?=\s*[-*] )", corpo):
        if re.match(rf"\s*[-*]\s*\**{inizio}", voce, re.I):
            return voce.split("\n\n")[0].split("\n|")[0]
    return ""


def controlla_esiti(dir_p: Path, da: int, registro: list[tuple[str, str, set[int]]] | None = None,
                    dove: str = "progetto.md") -> None:
    if not dir_p.is_dir():
        avvisi.append(f"prototipi: {dir_p} non trovato")
        return
    esiti = sorted(p for p in dir_p.glob("*/ESITO.md") if num(p.parent.name[:4]) >= da)
    for p in esiti:
        nome = f"{p.parent.name}/ESITO.md"
        testo = leggi(p, nome)
        if testo is None:
            continue
        crit = sezione(testo, "Ipotesi e criterio") or ""
        # stato «in corso» dichiarato nella testata: criterio scritto (e congelato), esecuzione non conclusa
        in_corso = bool(re.search(r"^\s*-\s*\*\*Stato\*\*\s*:\s*in corso\b", testo.split("\n## ", 1)[0], re.M | re.I))
        testa, righe = tabella(crit)
        if not (testa and testa[0].startswith("punto")):
            errori.append(f"{nome}: manca la tabella «Punto | Soglia | Esito» del criterio")
        else:
            col = next((i for i, h in enumerate(testa) if h.startswith("esito")), len(testa) - 1)
            for r in righe:
                e = pulisci(r[col]).lower() if col < len(r) else ""
                if in_corso and e:
                    errori.append(f"{nome}: «Stato: in corso» ma il punto {pulisci(r[0])} ha già un esito: chiudere lo stato")
                elif not in_corso and not re.match(r"(sì|si|no)\b", e):
                    errori.append(f"{nome}: punto {pulisci(r[0])} senza esito sì o no")
        verd = sezione(testo, "Verdetto")
        solo = "\n".join(l for l in (verd or "").splitlines()  # le altre righe della sezione nominano i verdetti
                         if not re.match(r"\W*(Verdetto prima|Criterio reinterpretato|Punti falliti)", l))
        verdetto = verd is not None and re.search(r"confermata|smentita|parziale|non concluso", solo, re.I)
        if in_corso:
            avvisi.append(f"{nome}: in corso, controlli su esiti, verdetto, verifica indipendente e registro dei "
                          f"semi rinviati alla chiusura")
            if verdetto:
                errori.append(f"{nome}: «Stato: in corso» ma con un verdetto: chiudere lo stato")
        elif not verdetto:
            errori.append(f"{nome}: verdetto mancante o non tra confermata, smentita, parziale, non concluso")
        ver = sezione(testo, "Verifica indipendente")
        if not in_corso and ver is not None and ver.strip() and not re.search(r"non richiesta", ver.split("\n- ")[0], re.I):
            m = re.search(r"Verdetto prima della verifica\**\s*:\s*(.*)", verd or "")
            if not m or pulisci(m.group(1)) in ("", "—", "-") or m.group(1).lstrip().startswith("<"):
                errori.append(f"{nome}: verifica indipendente senza «Verdetto prima della verifica»")
            m = re.search(r"Portata\**\s*:\s*(.*)", verd or "")
            if not m or not pulisci(m.group(1)) or m.group(1).lstrip().startswith("<"):
                errori.append(f"{nome}: verifica indipendente senza la riga «Portata» del verdetto (piena o limitata)")
        di_verifica, di_taratura = semi(voce_elenco(crit, "Dati di verifica")), semi(voce_elenco(crit, "Dati di taratura"))
        for s in sorted(di_verifica & di_taratura, key=int):
            errori.append(f"{nome}: il seme {s} è sia di taratura sia di verifica")
        if registro is not None:
            n = num(p.parent.name[:4])
            for s in sorted(di_verifica, key=int):
                prima = sorted({x for seme, _, prove in registro if seme == s for x in prove if x < n})
                usi = [uso for seme, uso, prove in registro if seme == s and n in prove]
                if prima:
                    errori.append(f"{nome}: il seme di verifica {s} era già usato da P-{prima[0]:03d}: per questa "
                                  f"prova vale come taratura")
                elif in_corso:
                    if any(uso != "verifica (in corso)" for uso in usi):
                        errori.append(f"{nome}: «Stato: in corso» ma il seme {s} è nel registro come «{usi[0]}»: "
                                      f"atteso «verifica (in corso)» o nessuna riga")
                elif any("in corso" in uso for uso in usi):
                    errori.append(f"{nome}: prova conclusa ma il seme {s} è ancora «verifica (in corso)» nel registro "
                                  f"dei semi: aggiornare la riga a «verifica»")
                elif not any(seme == s and "verifica" in uso and n in prove for seme, uso, prove in registro):
                    errori.append(f"{nome}: il seme di verifica {s} non è nel registro dei semi di {dove} "
                                  f"come verifica di P-{n:03d}")
    info.append(f"ESITO.md controllati: {len(esiti)}")


def controlla_piano(stato: str, q: dict[str, str], d: dict[str, str], dir_changes: Path | None = None,
                    spec: str | None = None) -> None:
    corpo = sezione(stato, "Implementazione")
    testa, righe = tabella(corpo or "")
    righe = [r for r in righe if any(pulisci(c) for c in r)]
    if not righe:
        info.append("piano delle change assente o vuoto (normale prima di LCA)")
        return

    def col(nome: str, ripiego: int) -> int:
        return next((i for i, h in enumerate(testa) if h.startswith(nome)), ripiego)

    c_id, c_nome, c_copre, c_dip, c_stato = col("#", 0), col("change", 1), col("copre", 2), col("dipende", 3), col("stato", 4)
    piano = []
    for r in righe:
        if len(r) <= max(c_id, c_nome, c_copre, c_dip, c_stato):
            avvisi.append(f"piano: riga non leggibile «{'|'.join(r)[:80]}»")
            continue
        nome = re.match(r"\s*\x60?([^\x60:]+)", r[c_nome])
        piano.append({"id": pulisci(r[c_id]), "nome": nome.group(1).strip() if nome else "?",
                      "copre": r[c_copre], "dip": r[c_dip],
                      "stato": pulisci(r[c_stato]).split(":")[0].split("(")[0].strip().lower()})
    posizione = {num(c["id"]): i for i, c in enumerate(piano)}

    def dipendenze(testo: str) -> list[int]:
        testo = re.sub(r"\(.*?\)", "", testo).strip()
        out = []
        for parte in re.split(r",\s*", testo):
            m = re.fullmatch(r"[A-Za-z]*(\d+)\s*[–-]\s*[A-Za-z]*(\d+)", parte.strip())
            out += list(range(int(m.group(1)), int(m.group(2)) + 1)) if m else [int(x) for x in re.findall(r"\d+", parte)]
        return out

    coperte, citazioni = set(), {}
    for i, c in enumerate(piano):
        chi = f"change {c['id']} {c['nome']}"
        if c["stato"] not in STATI_CHANGE:
            errori.append(f"{chi}: stato sconosciuto {c['stato']!r}")
        d_citate = espandi(c["copre"], "D")
        coperte |= d_citate
        for x in sorted(d_citate - set(d), key=num):
            errori.append(f"{chi}: {x} non è nel registro delle decisioni")
        for x in sorted(espandi(c["copre"], "Q"), key=num):
            citazioni.setdefault(x, []).append(i)
            if x not in q:
                errori.append(f"{chi}: {x} non è nel backlog")
        for n in dipendenze(c["dip"]):
            j = posizione.get(n)
            if j is None:
                errori.append(f"{chi}: dipende dalla change {n}, che non esiste")
            elif j >= i:
                errori.append(f"{chi}: dipende dalla change {piano[j]['id']}, che non viene prima")
            elif c["stato"] == "archiviata" and piano[j]["stato"] != "archiviata":
                errori.append(f"{chi}: archiviata, ma la change {piano[j]['id']} da cui dipende è {piano[j]['stato']}")
    rinviate = set()
    for riga in stato.splitlines():
        if re.search(r"rinviat", riga):
            rinviate |= {x for x in espandi(riga, "D") if re.search(rf"\b{x}\b[^|\n]*rinviat", riga)}
    for x in sorted(set(d) - coperte - rinviate, key=num):
        errori.append(f"piano: {x} non è coperta da nessuna change né rinviata")
    for x, idx in sorted(citazioni.items(), key=lambda v: num(v[0])):
        if q.get(x) == "aperta" and all(piano[i]["stato"] == "archiviata" for i in idx):
            errori.append(f"piano: {x} è aperta ma assegnata solo a change archiviate "
                          f"({', '.join(piano[i]['id'] for i in idx)})")
    for c in piano:
        if c["stato"] in ("da fare", "in corso"):
            sue = sorted((x for x in espandi(c["copre"], "Q") if q.get(x) in Q_APERTE), key=num)
            if len(sue) > VOCI_MAX:
                avvisi.append(f"change {c['id']} {c['nome']}: {len(sue)} voci Q aperte ({', '.join(sue)}), oltre "
                              f"{VOCI_MAX}: dividerla, o portare correzioni e residui in una change di consolidamento")
    # condizioni di successo: ognuna sta nella change che la misura sul prodotto, o è un rischio accettato
    rischi = sezione(stato, "Rischi accettati") or ""
    copre = " ".join(c["copre"] for c in piano)
    nomi, ident = {c["nome"].lower() for c in piano}, {c["id"] for c in piano}
    # finché un incremento non è al suo LCA le sue change non sono nel piano: le sue voci tracciate portano le sue condizioni
    incrementi = " ".join(" ".join(cs) for h, b in sezioni(stato).items() if h.lower().startswith("increment")
                          for x, cs in righe_q(b) if q.get(x) in Q_TRACCIATE)
    for cs_id, cs in ((m.group(1), celle(riga)) for riga in (spec or "").splitlines()
                      if (m := re.match(r"\|\s*\**(CS\d+)\**\s*\|", riga))):
        misura = " ".join(cs[3:]) if len(cs) > 3 else ""
        nominate = {x.lower() for x in re.findall(r"\x60([^\x60]+)\x60", misura)} & nomi
        numerate = ({num(x) for x in re.findall(r"\bchange\s+([A-Za-z]?\d+)\b", misura, re.I)}
                    & {num(x) for x in ident})
        if not (re.search(rf"\b{cs_id}\b", copre) or espandi(misura, "Q") & espandi(copre, "Q") or nominate
                or numerate or re.search(rf"\b{cs_id}\b", rischi) or re.search(rf"\b{cs_id}\b", incrementi)):
            errori.append(f"{cs_id}: nessuna change del piano la misura sul prodotto (la riga del piano non la cita, "
                          f"la sua misura non nomina una change né una voce Q del piano), non è un rischio accettato "
                          f"e nessuna voce tracciata di un incremento la porta")
    senza = sorted((x for x, s in q.items() if s in ("aperta", "bloccata") and x not in citazioni), key=num)
    if senza:
        info.append(f"voci aperte senza change: {', '.join(senza)}")
    fatte = sum(c["stato"] == "archiviata" for c in piano)
    info.append(f"piano: {len(piano)} change, {fatte} archiviate; {len(d)} decisioni, {len(coperte & set(d))} coperte")

    # cancelli: una voce dice prima di quale change va chiusa («Prima della change N»), in «Dopo LCA» o in un incremento
    per_id = {c["id"]: c for c in piano}
    per_nome = {c["nome"].lower(): c for c in piano}
    per_num = {num(c["id"]): c for c in piano}  # «change 8» trova la riga «C8» del piano
    righe, titolo = [], ""
    for riga in stato.splitlines():  # riga per riga: due sezioni possono avere lo stesso titolo
        if riga.startswith("## "):
            titolo = riga[3:].strip()
        elif m := re.match(r"\|\s*\**(Q\d+)\**\s*\|", riga):
            righe.append((titolo, m.group(1), celle(riga)))
    for titolo, ident, cs in righe:  # i cancelli di ogni sezione: backlog, «Dopo LCA», incrementi
        if stato_q(cs) not in Q_APERTE:
            continue
        bersagli = []
        for m in re.finditer(r"\bprima\s+(?:di\b|dell(?:a\b|['’])|del(?:le|i)?\b|entro\b)[^.;|\n]{0,40}?\bchanges?\s+"
                             r"((?:[A-Za-z]?\d+|`[^\x60]+`)(?:\s*(?:,|e)\s*(?:[A-Za-z]?\d+(?![\d-])|`[^\x60]+`))*)", " ".join(cs), re.I):
            for x in riferimenti_change(m.group(1)):
                c = per_id.get(x) or per_nome.get(x.lower()) or (per_num.get(num(x)) if x[-1].isdigit() else None)
                if c is None:
                    errori.append(f"{ident}: il cancello nomina la change «{x}», che non è nel piano")
                else:
                    bersagli.append(c)
        if bersagli and all(c["stato"] == "archiviata" for c in bersagli):
            errori.append(f"{ident} è aperta ma il suo cancello (change {', '.join(c['id'] for c in bersagli)}) "
                          f"è archiviata")
        elif not bersagli and priorita(cs) == "A" and titolo.lower().startswith("dopo lca"):
            avvisi.append(f"{ident}: priorità A aperta senza cancello (prima di quale change va chiusa)")

    # cartelle delle change: «in corso» con la cartella, nessun task aperto nell'archivio
    if dir_changes is not None and dir_changes.is_dir():
        aperte = {p.name for p in dir_changes.iterdir() if p.is_dir() and p.name != "archive"}
        dir_archivio = dir_changes / "archive"
        fatte_dir = sorted(p for p in dir_archivio.iterdir() if p.is_dir()) if dir_archivio.is_dir() else []
        nomi_fatte = {p.name.split("-", 3)[-1] for p in fatte_dir}
        for c in piano:
            chi = f"change {c['id']} {c['nome']}"
            if c["stato"] == "da fare" and c["nome"] in aperte:
                errori.append(f"{chi}: la cartella della change esiste ma nel piano è «da fare»")
            elif c["stato"] == "in corso" and c["nome"] not in aperte | nomi_fatte:
                avvisi.append(f"{chi}: «in corso» nel piano, ma la cartella della change manca")
        for p in fatte_dir:
            tasks = p / "tasks.md"
            if not tasks.is_file():
                continue
            aperti = sum(1 for riga in tasks.read_text(encoding="utf-8", errors="replace").splitlines()
                         if re.match(r"\s*[-*] \[ \]", riga))
            if aperti:
                avvisi.append(f"change archiviata {p.name}: {aperti} task senza segno di completamento")


def controlla_pesanti(radice: Path, cartelle: list[str]) -> None:
    """Uscite grezze versionate: le paga ogni clone e ogni ricerca, e nessuno le legge per intero."""
    try:
        r = subprocess.run(["git", "-C", str(radice), "ls-files", "-z", "--", *cartelle], capture_output=True, timeout=30, check=False)
    except (OSError, subprocess.TimeoutExpired):
        return
    if r.returncode:  # non è un repository git: niente è versionato
        return
    pesanti = sorted(((p.stat().st_size, nome) for nome in r.stdout.decode("utf-8", errors="replace").split("\0")
                      if nome and (p := radice / nome).is_file() and p.stat().st_size > PESANTE_MAX), reverse=True)
    if pesanti:
        mb = f"{sum(s for s, _ in pesanti) / 1e6:.1f}".replace(".", ",")
        avvisi.append(f"{len(pesanti)} file versionati oltre {PESANTE_MAX // 1000} KB sotto {', '.join(cartelle)} "
                      f"({mb} MB; i più grandi: {', '.join(n for _, n in pesanti[:3])}): un'uscita grezza va in "
                      ".gitignore, e l'esito tiene il comando che la rigenera, la sua impronta e l'estratto che decide "
                      "ogni punto (compressa, se rigenerarla costa)")


# ---------------------------------------------------------------- contesto


USCITA_STOP = 3  # codice d'uscita di --contesto quando vale un motivo per fermare il ciclo


def criteri_lca(stato: str) -> list[bool]:
    """I cinque criteri LCA della tabella dei traguardi: vero dove lo stato comincia con «sì». LCA è confermato
    quando lo è il quinto."""
    _, tab = tabella(sezione(stato, "Traguardi") or "")
    esito = {re.sub(r"\s+", " ", pulisci(r[0])): pulisci(r[-1]).lower() for r in tab if r and pulisci(r[0])}
    return [bool(re.match(r"s[iì]\b", esito.get(f"LCA {n}", ""))) for n in range(1, 6)]


def revisione_dovuta(stato: str) -> bool:
    """La revisione di coerenza è dovuta: le iterazioni eseguite hanno raggiunto quella dichiarata, o le change
    archiviate dall'ultima revisione sono cinque."""
    eseguite = re.search(r"Iterazioni eseguite:\s*\**(\d+)", stato)
    alla = re.search(r"Prossima revisione di coerenza:[^\n]*?iterazione\s+(\d+)", stato)
    archiviate = re.search(r"Change archiviate dall'ultima revisione di coerenza:\s*\**(\d+)", stato)
    return (bool(eseguite and alla and int(eseguite.group(1)) >= int(alla.group(1)))
            or bool(archiviate and int(archiviate.group(1)) >= REVISIONE_CHANGE))


def revisioni_in_attesa(stato: str, cartella_revisioni: Path) -> list[Path]:
    """Le revisioni d'impegno scritte dopo l'ultima confermata."""
    if not cartella_revisioni.is_dir():
        return []
    confermata = re.search(r"Ultima revisione d'impegno confermata:\s*\**R?(\d+)", stato)
    ultima = int(confermata.group(1)) if confermata else 0
    return sorted(p for p in cartella_revisioni.glob("R*.md") if num(p.stem) > ultima)


def profilo(progetto: str) -> dict[str, bool]:
    """Le caratteristiche del profilo di progetto.md che decidono una parte da leggere. Una riga a «no» la spegne;
    ogni altro valore (un segnaposto <…>), la riga o la sezione assente valgono sì: i progetti esistenti non migrano."""
    righe = {"due modi": r"due modi", "sessioni": r"sessioni"}
    attive = dict.fromkeys(righe, True)
    for r in tabella(sezione(progetto, "Profilo") or "")[1]:
        for chiave, caratteristica in righe.items():
            if len(r) > 1 and re.search(caratteristica, pulisci(r[0]), re.I) and re.match(r"no\b", pulisci(r[1]), re.I):
                attive[chiave] = False
    return attive


def da_leggere(stato: str, cartella_revisioni: Path | None, progetto: str) -> list[str]:
    """Le parti della skill da leggere all'avvio di questa iterazione (SKILL.md, tabella delle parti a richiesta)."""
    parti = []
    if criteri_lca(stato)[4]:
        parti.append("dopo-lca.md")
    if revisione_dovuta(stato) or (cartella_revisioni is not None and revisioni_in_attesa(stato, cartella_revisioni)):
        parti.append("revisioni.md")
    attive = profilo(progetto)
    if attive["due modi"]:
        parti.append("due-modi.md")
    if attive["sessioni"]:
        parti.append("sessioni.md")
    return parti


def motivi_stop(stato: str, cartella_revisioni: Path) -> list[str]:
    """I motivi per fermare il ciclo che i file mostrano (SKILL.md, «Arresto del ciclo»). Un problema che richiede
    l'utente (riferimento non configurato, branch in conflitto) resta all'agente: nessun file lo mostra."""
    motivi = []
    si = criteri_lca(stato)
    if all(si[:4]) and not si[4]:
        motivi.append("criteri LCA 1-4 soddisfatti: scrivi la revisione d'impegno «proposta LCA» e proponi "
                      "l'implementazione")
    voci = [stato_q(celle(riga)) for riga in stato.splitlines() if re.match(r"\|\s*\**Q\d+\**\s*\|", riga)]
    piano = sezione(stato, "Implementazione") or ""
    da_fare = [r for r in tabella(piano)[1] if len(r) > 1 and re.fullmatch(r"[A-Za-z]?\d+", pulisci(r[0]))
               and not any(pulisci(c).lower().startswith(("archiviat", "rinviat")) for c in r[2:])]
    if not any(s in ("aperta", "in corso") for s in voci) and not da_fare:
        motivi.append("nessuna voce aperta o in corso, e nessuna change da costruire")
    m = re.search(r"senza progressi:\s*\**(\d+)", stato)
    if m and int(m.group(1)) >= 3:
        motivi.append(f"{m.group(1)} iterazioni di fila senza progressi")
    if revisione_dovuta(stato):
        in_attesa = revisioni_in_attesa(stato, cartella_revisioni)
        proposta = [p.stem for p in in_attesa
                    if re.search(r"proposta LCA", p.read_text(encoding="utf-8", errors="replace"), re.I)]
        if len(in_attesa) > 1 or proposta:
            quali = ", ".join(proposta) if proposta else ", ".join(p.stem for p in in_attesa)
            motivi.append(f"una revisione d'impegno è dovuta e {quali} aspetta la conferma dell'utente")
    return motivi


def contesto(ids: list[str], file: list[tuple[str, str]], diari: list[tuple[str, str]],
             cartella_revisioni: Path | None = None, progetto: str = "") -> int:
    """Ciò che serve per cominciare un'iterazione, con file:riga, così nessun file si legge intero. file: stato,
    archivio, specifica (nome, testo grezzo); diari: i file per mese e diario.md, in ordine; progetto: il testo di
    progetto.md, per il profilo. Senza ID comincia con le parti della skill da leggere, se ce ne sono, e chiude con
    i motivi per fermare il ciclo, se ce ne sono, in una riga «STOP:», e restituisce USCITA_STOP."""
    def corto(riga: str, n: int) -> str:
        riga = riga.strip()
        return riga if len(riga) <= n else riga[:n] + " […]"

    def vuota(testo: str) -> str:  # i formati nei commenti non sono voci; i numeri di riga restano
        return re.sub(r"<!--.*?-->", lambda m: "\n" * m.group().count("\n"), testo, flags=re.S)

    file = [(nome, vuota(testo)) for nome, testo in file]
    diari = [(nome, vuota(testo)) for nome, testo in diari]
    titoli = [(nome, i, riga) for nome, testo in diari
              for i, riga in enumerate(testo.splitlines(), 1) if riga.startswith("## ")]
    ids = [x for x in ids if x.strip()]
    if ids:
        for ident in ids:
            cita = re.compile(rf"(?<![\w-]){re.escape(ident)}(?![\w-]|\d)")
            lettera = re.fullmatch(r"([A-Z]+)\d+", ident)  # lo cita anche un intervallo: «Q2-Q4» cita Q3

            def citato(testo: str) -> bool:
                return bool(cita.search(testo)) or (lettera is not None and ident in espandi(testo, lettera.group(1)))

            print(f"== {ident}")
            for nome, testo in file:
                for i, riga in enumerate(testo.splitlines(), 1):
                    if citato(riga):
                        sua = re.match(rf"\|\s*\**{re.escape(ident)}\**\s*\|", riga)  # la sua riga: intera
                        print(f"{nome}:{i}: {corto(riga, 4000 if sua else 240)}")
            for nome, testo in diari:
                righe = testo.splitlines()
                inizi = [i for i, riga in enumerate(righe) if riga.startswith("## ")]
                for a, b in zip(inizi, inizi[1:] + [len(righe)]):
                    if citato("\n".join(righe[a:b])):
                        print(f"{nome}:{a + 1}: {corto(righe[a], 160)}")
        return 0
    nome_stato, stato = file[0]
    righe = stato.splitlines()
    parti = da_leggere(stato, cartella_revisioni, vuota(progetto))
    if parti:
        print("da leggere: " + ", ".join(parti))
    print(f"== {nome_stato}: contatori")
    for riga in righe:
        if riga.startswith("## "):
            break
        if riga.strip() and not riga.startswith("# "):
            print(corto(riga, 240))
    print("== traguardi")
    _, tab = tabella(sezione(stato, "Traguardi") or "")
    for r in tab:
        if r and pulisci(r[0]):
            print(f"{pulisci(r[0])}: {corto(pulisci(r[-1]), 100)}")
    numerate = list(enumerate(righe, 1))
    aperte = [(priorita(celle(riga)) or "?", num(m.group(1)), i, m.group(1), celle(riga)) for i, riga in numerate
              if (m := re.match(r"\|\s*\**(Q\d+)\**\s*\|", riga)) and stato_q(celle(riga)) in Q_APERTE]
    print(f"== voci aperte: {len(aperte)}")
    alte = any(pri in ("A", "B") for pri, *_ in aperte)  # con voci A o B aperte, le C sono solo nominate
    for pri, _, i, ident, cs in sorted(aperte):
        if not (alte and pri == "C"):
            print(f"{nome_stato}:{i}: {ident} {pri} {stato_q(cs)} · {corto(pulisci(cs[1]), 110)}")
    if alte and any(pri == "C" for pri, *_ in aperte):
        print("C: " + ", ".join(ident for pri, _, _, ident, _ in sorted(aperte) if pri == "C"))
    print("== domande per l'utente non decise")
    for i, riga in numerate:
        if (m := re.match(r"\|\s*\**(U\d+)", riga)) and not re.search(r"\bdeci[ds]", riga, re.I):
            print(f"{nome_stato}:{i}: {m.group(1)} · {corto(pulisci((celle(riga) + [''])[1]), 110)}")
    print("== change non archiviate")
    piano = False
    for i, riga in numerate:
        if riga.startswith("## "):
            piano = riga[3:].strip().lower().startswith("implementazione")
        elif piano and riga.lstrip().startswith("|"):
            cs = celle(riga)
            if (len(cs) > 1 and re.fullmatch(r"[A-Za-z]?\d+", pulisci(cs[0]))
                    and not any(pulisci(c).lower().startswith("archiviat") for c in cs[2:])):
                print(f"{nome_stato}:{i}: {pulisci(cs[0])} {corto(pulisci(cs[1]), 80)} · {corto(pulisci(cs[-1]), 40)}")
    print("== ultime voci del diario")
    for nome, i, riga in titoli[-3:]:
        print(f"{nome}:{i}: {corto(riga, 160)}")
    motivi = motivi_stop(stato, cartella_revisioni) if stato.strip() and cartella_revisioni is not None else []
    if motivi:
        print("STOP: " + "; ".join(motivi))
        return USCITA_STOP
    return 0


# ---------------------------------------------------------------- avvio


def main() -> int:
    ap = argparse.ArgumentParser(description="Controllo meccanico dei file della spirale (sola lettura).")
    ap.add_argument("--radice", default=".", help="radice del progetto (predefinita: la directory corrente)")
    ap.add_argument("--specifica", default="docs/architettura.md", help="specifica, relativa alla radice")
    ap.add_argument("--affinamento", default="docs/affinamento", help="cartella di stato, diario e revisioni")
    ap.add_argument("--prototipi", default="prototipi", help="cartella dei prototipi")
    ap.add_argument("--prototipi-da", type=int, default=0, metavar="N",
                    help="controlla solo gli ESITO.md dei prototipi da N in poi (quelli scritti con i modelli nuovi)")
    ap.add_argument("--diario-da", default="", metavar="AAAA-MM-GG",
                    help="non segnalare il formato delle voci del diario precedenti a questa data")
    ap.add_argument("--tetto-da", default=None, metavar="AAAA-MM-GG",
                    help="non segnalare la lunghezza delle voci del diario precedenti a questa data (predefinita: --diario-da)")
    ap.add_argument("--progetto", default=None,
                    help="progetto.md, con il profilo e con il registro dei semi di un progetto che non ha semi.md "
                         "accanto a stato.md (predefinito: il primo fra accanto a stato.md, .claude/skills/spirale/ "
                         "del progetto, accanto a modelli/)")
    ap.add_argument("--openspec", default="openspec/changes", help="cartella delle change di OpenSpec, relativa alla radice")
    ap.add_argument("--contesto", nargs="*", default=None, metavar="ID",
                    help="stampa ciò che serve per cominciare un'iterazione (contatori, voci aperte, ultime voci del "
                         "diario) o, con gli ID (Q12 D7 U3 P-041), dove sono citati, con file:riga; nessun controllo")
    a = ap.parse_args()
    radice = Path(a.radice).resolve()
    aff = radice / a.affinamento
    # prima i file del progetto: la cartella della skill può essere quella dell'utente, condivisa da più progetti
    posti = [d / "progetto.md" for d in (aff, radice / ".claude/skills/spirale", Path(__file__).resolve().parent.parent)]
    progetto_p = Path(a.progetto) if a.progetto else next((p for p in posti if p.is_file()), posti[-1])

    trovati = (aff / "stato.md").exists() or (radice / a.specifica).exists()
    stato = leggi(aff / "stato.md", "stato", trovati)
    spec = leggi(radice / a.specifica, "specifica", trovati)
    mesi = (sorted(p for p in (aff / "diario").iterdir() if re.fullmatch(r"\d{4}-\d{2}\.md", p.name))
            if (aff / "diario").is_dir() else [])  # solo i file per mese: ogni altro file lì non è diario
    if a.contesto is not None:
        def grezzo(p: Path) -> str:
            return p.read_text(encoding="utf-8", errors="replace") if p.is_file() else ""

        def nome(p: Path) -> str:
            return str(p.relative_to(radice)) if p.is_relative_to(radice) else str(p)

        return contesto(a.contesto,
                        [(nome(p), grezzo(p)) for p in (aff / "stato.md", aff / "stato-archivio.md", radice / a.specifica)],
                        [(nome(p), grezzo(p)) for p in (*mesi, aff / "diario.md")], aff / "revisioni",
                        grezzo(progetto_p))
    corrente = leggi(aff / "diario.md", "diario", stato is not None)
    vecchi = [t for p in mesi if (t := leggi(p, "diario")) is not None]
    diario = "\n".join([*vecchi, corrente]) if corrente is not None else None
    archivio_p = aff / "stato-archivio.md"
    archivio = leggi(archivio_p, "archivio") if archivio_p.exists() else None

    def prova(nome: str, f, *args):
        try:
            return f(*args)
        except Exception as e:  # gli altri controlli proseguono, ma un controllo non eseguito non è un controllo passato
            errori.append(f"controllo «{nome}» non eseguito: {type(e).__name__}: {e}")
            return None

    if stato is None and spec is None:
        errori.append(f"nessun file della spirale in {radice}: controlla --radice e i percorsi")
    q, d, rischi = {}, {}, set()
    if stato is not None:
        q = prova("backlog", controlla_backlog, stato, archivio) or {}
        rischi = prova("rischi accettati", controlla_rischi, stato) or set()
        prova("revisioni", controlla_revisioni, stato, aff / "revisioni")
        prova("soglia delle revisioni", controlla_soglia, "stato.md", stato.partition("\n## ")[0])
        if diario is not None:
            prova("diario", controlla_diario, stato, diario, a.diario_da, corrente, a.tetto_da)
    if spec is not None:
        d = prova("registro delle decisioni", registro_d, spec) or {}
        if not d:
            avvisi.append("specifica: registro delle decisioni (righe «| D<n> |») non trovato")
        prova("specifica", controlla_specifica, spec, q, d, rischi)
        prova("citazioni nella specifica", controlla_citazioni, "specifica", spec, q, d)
    if stato is not None:
        prova("citazioni in stato.md", controlla_citazioni, "stato.md", stato, q, d)
        prova("piano delle change", controlla_piano, stato, q, d, radice / a.openspec, spec)
        prova("rischi accettati delle voci", controlla_rischi_voci, stato, rischi)
    if spec is not None and stato is not None:
        prova("condizioni di successo", controlla_condizioni, spec, stato, q)
    corpo, dove = prova("registro dei semi", corpo_registro, aff, progetto_p) or (None, "progetto.md")
    registro = prova("registro dei semi", registro_semi, corpo)
    prova("registro dei semi", controlla_registro_semi, corpo)
    prova("ESITO.md", controlla_esiti, radice / a.prototipi, a.prototipi_da, registro, dove)
    if (config := radice / Path(a.openspec).parent / "config.yaml").is_file():
        prova("soglia delle revisioni", controlla_soglia, "config.yaml", config.read_text(encoding="utf-8"))
    prova("file pesanti", controlla_pesanti, radice, [a.prototipi, a.openspec])

    for x in info:
        print("info:", x)
    for x in avvisi:
        print("AVVISO:", x)
    for x in errori:
        print("ERRORE:", x)
    print(f"{len(errori)} errori, {len(avvisi)} avvisi")
    return 1 if errori else 0


if __name__ == "__main__":
    sys.exit(main())
