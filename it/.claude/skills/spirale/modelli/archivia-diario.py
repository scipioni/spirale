#!/usr/bin/env python3
"""Sposta le voci più vecchie di diario.md nei file per mese diario/AAAA-MM.md, senza modificarle.

Il diario è in sola aggiunta e nessuna voce si riscrive: spostare una voce nel file del suo mese ne conserva
il testo byte per byte. diario.md tiene l'intestazione e le ultime voci, le sole che un'iterazione legge; i
file per mese si consultano per ID o per data (grep, o controlla.py --contesto ID), mai per intero. Lo script
di controllo conta iterazioni, eventi e change archiviate su tutti i file, in ordine.

Solo libreria standard (Python 3.10+). Si lancia dalla radice del progetto, a una revisione di coerenza o
quando lo script di controllo avvisa che diario.md è cresciuto:

    python3 ~/.claude/skills/spirale/modelli/archivia-diario.py [--radice DIR] [--affinamento DIR] [--tieni N] [--prova]

Una voce comincia a ogni riga che inizia con «## » fuori da un commento HTML, come la legge lo script di
controllo (anche dentro un blocco di codice: una riga così non si scrive in una voce). Non sostituisce nessun
file se le voci non resterebbero in ordine (un file del mese che finisce dopo la prima voce da spostare), se
nessuna voce da spostare ha la data o se il testo da scrivere differisce da quello letto. I file nuovi si
scrivono accanto ai vecchi e poi si mettono al loro posto, prima i file per mese e per ultimo diario.md:
un'interruzione può lasciare una voce in entrambi, mai in nessuno, e l'esecuzione successiva non aggiunge di
nuovo una voce che il file del mese ha già. Poi si lancia lo script di controllo.
"""
import argparse
import os
import re
import sys
from pathlib import Path

HEADER = ("# Diario della spirale: {month}\n\nVoci spostate da `diario.md`, senza modifiche. Si consultano per ID o per data "
          "(grep, o lo script di controllo con `--contesto ID`), mai per intero.\n\n")
MONTH = re.compile(r"\d{4}-\d{2}\.md")


def load(path: Path) -> str:
    return path.read_bytes().decode("utf-8")  # dai byte: i fine riga restano come sono


def split(text: str) -> tuple[str, list[str]]:
    """Intestazione del file e sue voci, ciascuna dalla sua riga «## » alla successiva; i commenti non sono voci."""
    comments = [m.span() for m in re.finditer(r"<!--.*?-->", text, flags=re.S)]
    starts = [m.start() for m in re.finditer(r"^## ", text, flags=re.M)
              if not any(a <= m.start() < b for a, b in comments)]
    if not starts:
        return text, []
    return text[:starts[0]], [text[a:b] for a, b in zip(starts, starts[1:] + [len(text)])]


def date(entry: str) -> str:
    m = re.match(r"## (\d{4}-\d{2}-\d{2})", entry)
    return m.group(1) if m else ""


def archive(journal: Path, folder: Path, keep: int, dry_run: bool) -> int:
    if not journal.is_file():
        print(f"ERRORE: {journal} non trovato")
        return 1
    text = load(journal)
    mark = "\ufeff" if text.startswith("\ufeff") else ""  # il segno d'ordine dei byte resta in testa a diario.md
    head, found = split(text[len(mark):])
    head = mark + head
    move, kept = found[:-keep], found[-keep:]
    if not move:
        print(f"niente da spostare: diario.md ha {len(found)} voci, ne restano {keep}")
        return 0
    if not any(date(e) for e in move):
        print("ERRORE: nessuna voce da spostare ha la data nel titolo: nulla di scritto")
        return 1
    months: dict[str, list[str]] = {}
    month = next(date(e)[:7] for e in move if date(e))
    for e in move:
        month = date(e)[:7] or month  # una voce senza data segue quella che la precede
        months.setdefault(month, []).append(e)
    if list(months) != sorted(months):
        print("ERRORE: le voci di diario.md non sono in ordine di data: nulla di scritto")
        return 1
    if folder.exists() and not folder.is_dir():
        print(f"ERRORE: {folder} non è una cartella: nulla di scritto")
        return 1
    later = sorted(p.stem for p in folder.iterdir() if MONTH.fullmatch(p.name) and p.stem > max(months)) if folder.is_dir() else []
    if later:
        print(f"ERRORE: diario/{later[0]}.md viene dopo le voci da spostare: nulla di scritto")
        return 1
    if head + "".join(e for g in months.values() for e in g) + "".join(kept) != text:
        print("ERRORE: il testo da scrivere differisce da quello letto: nulla di scritto")
        return 1
    writes: dict[Path, str] = {}
    already = 0
    for month, group in months.items():
        path = folder / f"{month}.md"
        old = load(path) if path.is_file() else HEADER.format(month=month)
        there = split(old)[1]
        new = [e for e in group if e not in there]  # lasciata lì da uno spostamento interrotto: non si aggiunge di nuovo
        already += len(group) - len(new)
        last = max((date(e) for e in there), default="")
        first = next((date(e) for e in new if date(e)), "")
        if last and first and first < last:
            print(f"ERRORE: {path.name} finisce il {last}, la prima voce da spostare è del {first}: nulla di scritto")
            return 1
        if new:
            writes[path] = old + ("" if old.endswith("\n") else "\n") + "".join(new)
        print(f"diario/{month}.md: {len(new)} voci, {sum(len(e.encode('utf-8')) for e in new) / 1000:.1f} KB")
    writes[journal] = head + "".join(kept)
    if already:
        print(f"{already} voci erano già nei file per mese: non aggiunte di nuovo")
    print(f"diario.md: da {len(text.encode('utf-8')) / 1000:.1f} a {len(writes[journal].encode('utf-8')) / 1000:.1f} KB, "
          f"restano {len(kept)} voci")
    if dry_run:
        print("prova: nulla di scritto")
        return 0
    folder.mkdir(exist_ok=True)
    ready: list[tuple[Path, Path]] = []
    try:
        for path, new in writes.items():  # ogni file prima accanto al suo posto: un errore qui non sostituisce nulla
            temp = path.with_name(path.name + ".tmp")
            ready.append((temp, path))
            temp.write_bytes(new.encode("utf-8"))
        for temp, path in ready:  # prima i file per mese, per ultimo diario.md
            os.replace(temp, path)
    finally:
        for temp, _ in ready:
            temp.unlink(missing_ok=True)
    print("fatto: ora lancia lo script di controllo")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Sposta le voci più vecchie del diario in diario/AAAA-MM.md, senza modificarle.")
    ap.add_argument("--radice", default=".", help="radice del progetto (predefinita: la directory corrente)")
    ap.add_argument("--affinamento", default="docs/affinamento", help="cartella di stato e diario, relativa alla radice")
    ap.add_argument("--tieni", type=int, default=5, metavar="N", help="voci che restano in diario.md (predefinito 5, almeno 1)")
    ap.add_argument("--prova", action="store_true", help="dice che cosa si sposterebbe, non scrive nulla")
    a = ap.parse_args()
    if a.tieni < 1:
        ap.error("--tieni: almeno una voce resta in diario.md")
    spir = Path(a.radice).resolve() / a.affinamento
    try:
        return archive(spir / "diario.md", spir / "diario", a.tieni, a.prova)
    except (OSError, UnicodeError) as e:
        print(f"ERRORE: {type(e).__name__}: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
