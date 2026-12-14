#!/usr/bin/env python3
"""Misura quanto costano le sessioni di un progetto, dalle trascrizioni che l'harness conserva.

Il costo del metodo altrimenti è una stima dalle dimensioni dei file. Claude Code tiene una trascrizione JSONL
per sessione e per sottoagente, e ogni risposta del modello porta i token usati: questo script li somma per
giorno, dice la quota spesa nei sottoagenti e conta le deleghe con la lunghezza delle consegne. Legge solo
numeri e lunghezze, non stampa alcun testo delle sessioni e non scrive nulla.

Solo libreria standard (Python 3.10+). Si lancia dalla radice del progetto, a una revisione d'impegno:

    python3 .claude/skills/spirale/modelli/costo-sessioni.py [--radice DIR] [--trascrizioni DIR]
        [--dal AAAA-MM-GG] [--al AAAA-MM-GG]

Senza --trascrizioni cerca in ~/.claude/projects/ la cartella della radice del progetto (il percorso con ogni
carattere che non è una lettera o una cifra sostituito da «-»). I giorni sono quelli delle marche temporali,
in UTC. Una risposta scritta più volte in una trascrizione (streaming, sessione ripresa) si conta una volta.
«Letti» sono i token del contesto riletti dalla cache a ogni passo, «scritti» quelli messi in cache, «uscita»
quelli scritti dal modello; l'ingresso fuori dalla cache si somma agli «scritti». La quota dei sottoagenti è
sui token letti. Uscita 1 se non trova trascrizioni: la misura manca, non è zero.
"""
import argparse
import json
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

STRUMENTI_DI_DELEGA = ("Agent", "Task")


def cartella_di(radice: Path) -> Path:
    return Path.home() / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(radice))


def misura(file: list[Path], dal: str, al: str) -> tuple[dict, dict, list[int], int]:
    """Uso per giorno, uso dei sottoagenti, lunghezze delle consegne e numero di trascrizioni di sottoagenti."""
    giorni: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    sotto: dict[str, int] = defaultdict(int)
    consegne: list[int] = []
    visti: set[tuple] = set()
    agenti = 0
    for f in file:
        laterale = "subagents" in f.parts
        contato = False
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
                contato = True
                for blocco in msg.get("content") or []:
                    if isinstance(blocco, dict) and blocco.get("type") == "tool_use" and blocco.get("name") in STRUMENTI_DI_DELEGA:
                        consegne.append(len(str((blocco.get("input") or {}).get("prompt", ""))))
        agenti += laterale and contato
    return giorni, sotto, consegne, agenti


def m(n: float) -> str:
    return f"{n / 1e6:.1f}M".replace(".", ",")


def main() -> int:
    ap = argparse.ArgumentParser(description="Costo in token delle sessioni di un progetto, dalle trascrizioni (sola lettura).")
    ap.add_argument("--radice", default=".", help="radice del progetto (predefinita: la directory corrente)")
    ap.add_argument("--trascrizioni", default=None, help="cartella delle trascrizioni (predefinita: quella della radice in ~/.claude/projects)")
    ap.add_argument("--dal", default="", metavar="AAAA-MM-GG", help="primo giorno da contare")
    ap.add_argument("--al", default="", metavar="AAAA-MM-GG", help="ultimo giorno da contare")
    a = ap.parse_args()
    cartella = Path(a.trascrizioni) if a.trascrizioni else cartella_di(Path(a.radice).resolve())
    file = sorted(cartella.rglob("*.jsonl")) if cartella.is_dir() else []
    giorni, sotto, consegne, agenti = misura(file, a.dal, a.al)
    if not giorni:
        print(f"ERRORE: nessuna trascrizione con l'uso dei token in {cartella}: la misura manca")
        return 1
    totale: dict[str, int] = defaultdict(int)
    print(f"trascrizioni: {cartella} ({len(file)} file)")
    print(f"{'giorno':<12}{'richieste':>10}{'scritti':>10}{'letti':>10}{'uscita':>9}")
    for giorno in sorted(giorni):
        g = giorni[giorno]
        for k, v in g.items():
            totale[k] += v
        print(f"{giorno:<12}{g['richieste']:>10}{m(g['scritti']):>10}{m(g['letti']):>10}{m(g['uscita']):>9}")
    print(f"{'totale':<12}{totale['richieste']:>10}{m(totale['scritti']):>10}{m(totale['letti']):>10}{m(totale['uscita']):>9}")
    print(f"contesto letto per richiesta: {totale['letti'] / totale['richieste'] / 1000:.0f} mila token in media")
    quota = 100 * sotto["letti"] / totale["letti"] if totale["letti"] else 0
    print(f"sottoagenti: {agenti} trascrizioni, {sotto['richieste']} richieste, {quota:.0f}% dei token letti"
          + (f", {m(sotto['letti'] / agenti)} letti e {sotto['richieste'] / agenti:.0f} richieste ciascuno in media" if agenti else ""))
    if consegne:
        ordinate = sorted(consegne)
        print(f"deleghe: {len(consegne)}, consegna di {statistics.median(ordinate):.0f} caratteri alla mediana, "
              f"una su dieci oltre {ordinate[int(len(ordinate) * 0.9)]}, la più lunga {ordinate[-1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
