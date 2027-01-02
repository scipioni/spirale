#!/usr/bin/env python3
"""Misura quanto costano le sessioni di un progetto, dalle trascrizioni che l'harness conserva.

Il costo del metodo altrimenti è una stima dalle dimensioni dei file. Claude Code tiene una trascrizione JSONL
per sessione e per sottoagente, e ogni risposta del modello porta i token usati: questo script li somma per
giorno, dice la quota spesa nei sottoagenti e conta le deleghe con la lunghezza delle consegne. Legge solo
numeri e lunghezze, non stampa alcun testo delle sessioni e non scrive nulla.

Solo libreria standard (Python 3.10+). Si lancia dalla radice del progetto, a una revisione d'impegno:

    python3 ~/.claude/skills/spirale/modelli/costo-sessioni.py [--radice DIR] [--trascrizioni DIR]
        [--dal AAAA-MM-GG] [--al AAAA-MM-GG] [--opencode [DB] | --pi [DIR]]

Senza --trascrizioni cerca in ~/.claude/projects/ la cartella della radice del progetto (il percorso con ogni
carattere che non è una lettera o una cifra sostituito da «-»). Con --opencode legge invece il database in cui
opencode tiene le sue sessioni (predefinito ~/.local/share/opencode/opencode.db, aperto in sola lettura): le
sessioni con la cartella nella radice o sotto, una sessione figlia contata come sottoagente, gli strumenti
«task» e «subagent» come deleghe. Con --pi legge le sessioni di pi (predefinita la cartella della radice in
~/.pi/agent/sessions/, o sotto PI_CODING_AGENT_DIR), quelle nelle sue sottocartelle contate come sottoagenti. I giorni sono quelli delle marche temporali,
in UTC. Una risposta scritta più volte in una trascrizione (streaming, sessione ripresa) si conta una volta.
«Letti» sono i token del contesto riletti dalla cache a ogni passo, «scritti» quelli messi in cache, «uscita»
quelli scritti dal modello; l'ingresso fuori dalla cache si somma agli «scritti». La quota dei sottoagenti è
sui token letti. Un passo di un sottoagente è una richiesta: la riga dei passi dice quanto durano le deleghe e
quanta parte dei token dei sottoagenti prendono quelle lunghe. Uscita 1 se non trova trascrizioni: la misura manca, non è zero.
"""
import argparse
import json
import os
import re
import sqlite3
import statistics
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

STRUMENTI_DI_DELEGA = ("Agent", "Task")
STRUMENTI_DI_DELEGA_OPENCODE = ("task", "subagent")  # «task» fino a opencode 1.x, «subagent» nel motore V2
DB_OPENCODE = Path.home() / ".local" / "share" / "opencode" / "opencode.db"
LUNGA = 200  # passi oltre i quali una delega conta come lunga (deleghe.md ne chiede circa 100)


def cartella_di(radice: Path) -> Path:
    return Path.home() / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(radice))


def misura(file: list[Path], dal: str, al: str) -> tuple[dict, dict, list[int], list[tuple[int, int]]]:
    """Uso per giorno, uso dei sottoagenti, lunghezze delle consegne, passi e token letti di ogni sottoagente."""
    giorni: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    sotto: dict[str, int] = defaultdict(int)
    consegne: list[int] = []
    visti: set[tuple] = set()
    corse: list[tuple[int, int]] = []
    for f in file:
        laterale = "subagents" in f.parts
        passi = letti = 0
        with f.open(encoding="utf-8", errors="replace") as righe:
            for riga in righe:
                if '"usage"' not in riga:
                    continue
                try:
                    r = json.loads(riga)
                except ValueError:
                    continue
                msg = r.get("message") if isinstance(r, dict) else None
                uso = msg.get("usage") if isinstance(msg, dict) else None
                giorno = str(r.get("timestamp", ""))[:10] if isinstance(r, dict) else ""
                if not isinstance(uso, dict) or not giorno or (dal and giorno < dal) or (al and giorno > al):
                    continue
                chiave = (msg.get("id"), r.get("requestId"))
                if chiave != (None, None):
                    if chiave in visti:
                        continue
                    visti.add(chiave)
                avuto = dict(letti=uso.get("cache_read_input_tokens") or 0,
                             scritti=(uso.get("cache_creation_input_tokens") or 0) + (uso.get("input_tokens") or 0),
                             uscita=uso.get("output_tokens") or 0, richieste=1)
                for k, v in avuto.items():
                    giorni[giorno][k] += v
                    if laterale or r.get("isSidechain"):
                        sotto[k] += v
                passi += 1
                letti += avuto["letti"]
                for blocco in msg.get("content") or []:
                    if isinstance(blocco, dict) and blocco.get("type") == "tool_use" and blocco.get("name") in STRUMENTI_DI_DELEGA:
                        consegne.append(len(str((blocco.get("input") or {}).get("prompt", ""))))
        if laterale and passi:
            corse.append((passi, letti))
    return giorni, sotto, consegne, corse


def misura_opencode(db: Path, radice: Path, dal: str, al: str) -> tuple[dict, dict, list[int], list[tuple[int, int]]]:
    """Le stesse misure dal database di opencode: una richiesta per ogni risposta del modello che porta token."""
    giorni: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    sotto: dict[str, int] = defaultdict(int)
    consegne: list[int] = []
    figlie: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    try:
        sessioni = {sid: padre is not None for sid, padre, cartella in
                    con.execute("SELECT id, parent_id, directory FROM session")
                    if cartella == str(radice) or str(cartella).startswith(str(radice) + "/")}

        def giorno_di(ms) -> str:
            return datetime.fromtimestamp((ms or 0) / 1000, timezone.utc).strftime("%Y-%m-%d")

        for sid, creato, dati in con.execute("SELECT session_id, time_created, data FROM message"):
            if sid not in sessioni:
                continue
            try:
                msg = json.loads(dati)
            except ValueError:
                continue
            token = msg.get("tokens") if isinstance(msg, dict) and msg.get("role") == "assistant" else None
            if not isinstance(token, dict):
                continue
            cache = token.get("cache") or {}
            avuto = dict(letti=cache.get("read") or 0, scritti=(cache.get("write") or 0) + (token.get("input") or 0),
                         uscita=(token.get("output") or 0) + (token.get("reasoning") or 0), richieste=1)
            giorno = giorno_di((msg.get("time") or {}).get("created") or creato)
            if not any(avuto[k] for k in ("letti", "scritti", "uscita")) or (dal and giorno < dal) or (al and giorno > al):
                continue
            for k, v in avuto.items():
                giorni[giorno][k] += v
                if sessioni[sid]:
                    sotto[k] += v
            if sessioni[sid]:
                figlie[sid][0] += 1
                figlie[sid][1] += avuto["letti"]
        for sid, creato, dati in con.execute("SELECT session_id, time_created, data FROM part"):
            if sid not in sessioni or not (dal <= giorno_di(creato) and (not al or giorno_di(creato) <= al)):
                continue
            try:
                parte = json.loads(dati)
            except ValueError:
                continue
            if isinstance(parte, dict) and parte.get("type") == "tool" and parte.get("tool") in STRUMENTI_DI_DELEGA_OPENCODE:
                consegne.append(len(str(((parte.get("state") or {}).get("input") or {}).get("prompt", ""))))
    finally:
        con.close()
    return giorni, sotto, consegne, [(passi, letti) for passi, letti in figlie.values()]


def cartella_pi_di(radice: Path) -> Path:
    base = Path(os.environ.get("PI_CODING_AGENT_DIR") or Path.home() / ".pi" / "agent").expanduser()
    return base / "sessions" / f"--{re.sub(r'[/:]', '-', str(radice).lstrip('/'))}--"


def misura_pi(cartella: Path, dal: str, al: str) -> tuple[dict, dict, list[int], list[tuple[int, int]]]:
    """Le stesse misure dalle sessioni di pi; quelle dei sottoagenti sono nelle sottocartelle (una per sessione che li lancia, con pi-subagents; subagents/ prima)."""
    giorni: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    sotto: dict[str, int] = defaultdict(int)
    consegne: list[int] = []
    visti: set[str] = set()
    corse: list[tuple[int, int]] = []
    for f in sorted(cartella.rglob("*.jsonl")):
        laterale = len(f.relative_to(cartella).parts) > 1
        passi = letti = 0
        with f.open(encoding="utf-8", errors="replace") as righe:
            for riga in righe:
                if '"usage"' not in riga:
                    continue
                try:
                    r = json.loads(riga)
                except ValueError:
                    continue
                msg = r.get("message") if isinstance(r, dict) and r.get("type") == "message" else None
                uso = msg.get("usage") if isinstance(msg, dict) and msg.get("role") == "assistant" else None
                giorno = str(r.get("timestamp", ""))[:10] if isinstance(r, dict) else ""
                if not isinstance(uso, dict) or not giorno or (dal and giorno < dal) or (al and giorno > al):
                    continue
                chiave = msg.get("responseId") or f"{r.get('id')} {r.get('timestamp')}"  # una sessione derivata (fork) ripete le voci della prima
                if chiave in visti:
                    continue
                visti.add(chiave)
                avuto = dict(letti=uso.get("cacheRead") or 0, scritti=(uso.get("cacheWrite") or 0) + (uso.get("input") or 0),
                             uscita=uso.get("output") or 0, richieste=1)
                for k, v in avuto.items():
                    giorni[giorno][k] += v
                    if laterale:
                        sotto[k] += v
                passi += 1
                letti += avuto["letti"]
                for blocco in msg.get("content") or []:
                    if isinstance(blocco, dict) and blocco.get("type") == "toolCall" and blocco.get("name") in ("subagent", "Agent"):
                        consegne.append(len(str((blocco.get("arguments") or {}).get("prompt", ""))))
        if laterale and passi:
            corse.append((passi, letti))
    return giorni, sotto, consegne, corse


def m(n: float) -> str:
    return f"{n / 1e6:.1f}M".replace(".", ",")


def main() -> int:
    ap = argparse.ArgumentParser(description="Costo in token delle sessioni di un progetto, dalle trascrizioni (sola lettura).")
    ap.add_argument("--radice", default=".", help="radice del progetto (predefinita: la directory corrente)")
    ap.add_argument("--trascrizioni", default=None, help="cartella delle trascrizioni (predefinita: quella della radice in ~/.claude/projects)")
    ap.add_argument("--dal", default="", metavar="AAAA-MM-GG", help="primo giorno da contare")
    ap.add_argument("--al", default="", metavar="AAAA-MM-GG", help="ultimo giorno da contare")
    ap.add_argument("--opencode", nargs="?", const=str(DB_OPENCODE), default=None, metavar="DB",
                    help=f"legge le sessioni di opencode dal suo database (predefinito: {DB_OPENCODE})")
    ap.add_argument("--pi", nargs="?", const="", default=None, metavar="DIR",
                    help="legge le sessioni di pi (predefinita: la cartella della radice in ~/.pi/agent/sessions)")
    a = ap.parse_args()
    if a.pi is not None and a.opencode is not None:
        ap.error("--pi e --opencode si escludono")
    radice = Path(a.radice).resolve()
    if a.opencode is not None:
        cartella = Path(a.opencode)
        if not cartella.is_file():
            print(f"ERRORE: nessun database di opencode in {cartella}: la misura manca")
            return 1
        try:
            giorni, sotto, consegne, corse = misura_opencode(cartella, radice, a.dal, a.al)
        except sqlite3.Error as e:
            print(f"ERRORE: il database di opencode {cartella} non si legge ({e}): la misura manca")
            return 1
        dove = f"sessioni di opencode: {cartella}, cartella {radice}"
    elif a.pi is not None:
        cartella = Path(a.pi) if a.pi else cartella_pi_di(radice)
        giorni, sotto, consegne, corse = misura_pi(cartella, a.dal, a.al)
        dove = f"sessioni di pi: {cartella}"
    else:
        cartella = Path(a.trascrizioni) if a.trascrizioni else cartella_di(radice)
        file = sorted(cartella.rglob("*.jsonl")) if cartella.is_dir() else []
        giorni, sotto, consegne, corse = misura(file, a.dal, a.al)
        dove = f"trascrizioni: {cartella} ({len(file)} file)"
    if not giorni:
        print(f"ERRORE: nessuna sessione con l'uso dei token in {cartella}: la misura manca")
        return 1
    totale: dict[str, int] = defaultdict(int)
    print(dove)
    print(f"{'giorno':<12}{'richieste':>10}{'scritti':>10}{'letti':>10}{'uscita':>9}")
    for giorno in sorted(giorni):
        g = giorni[giorno]
        for k, v in g.items():
            totale[k] += v
        print(f"{giorno:<12}{g['richieste']:>10}{m(g['scritti']):>10}{m(g['letti']):>10}{m(g['uscita']):>9}")
    print(f"{'totale':<12}{totale['richieste']:>10}{m(totale['scritti']):>10}{m(totale['letti']):>10}{m(totale['uscita']):>9}")
    print(f"contesto letto per richiesta: {totale['letti'] / totale['richieste'] / 1000:.0f} mila token in media")
    quota = 100 * sotto["letti"] / totale["letti"] if totale["letti"] else 0
    agenti = len(corse)
    print(f"sottoagenti: {agenti} trascrizioni, {sotto['richieste']} richieste, {quota:.0f}% dei token letti"
          + (f", {m(sotto['letti'] / agenti)} letti e {sotto['richieste'] / agenti:.0f} richieste ciascuno in media" if agenti else ""))
    if corse:
        passi = sorted(p for p, _ in corse)
        letti_lunghe, letti_tutte = sum(l for p, l in corse if p > LUNGA), sum(l for _, l in corse)
        print(f"passi dei sottoagenti: {statistics.median(passi):.0f} alla mediana, uno su dieci oltre {passi[int(len(passi) * 0.9)]}, "
              f"il più lungo {passi[-1]}; {sum(p > LUNGA for p in passi)} oltre {LUNGA} passi, con il "
              f"{100 * letti_lunghe / letti_tutte if letti_tutte else 0:.0f}% dei token letti dai sottoagenti")
    if consegne:
        ordinate = sorted(consegne)
        print(f"deleghe: {len(consegne)}, consegna di {statistics.median(ordinate):.0f} caratteri alla mediana, "
              f"una su dieci oltre {ordinate[int(len(ordinate) * 0.9)]}, la più lunga {ordinate[-1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
