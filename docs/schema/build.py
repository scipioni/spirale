#!/usr/bin/env python3
"""Builds the one-page schema of the method (A4 landscape) in English and
Italian: docs/spirale.svg + .pdf and it/docs/spirale.svg + .pdf.
Needs chromium for the PDFs:  python3 docs/schema/build.py"""
import math, pathlib, subprocess, html

ROOT = pathlib.Path(__file__).resolve().parents[2]
W, H = 1123, 794
INK, MUTE, RULE = "#111827", "#6b7280", "#e5e7eb"
VIOLET, VIOLET_L, AMBER, TEAL = "#6d28d9", "#ede9fe", "#d97706", "#0f766e"
FONT = "'Noto Sans', Inter, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'Noto Sans Mono', 'DejaVu Sans Mono', Menlo, Consolas, monospace"

T = {
 "en": dict(
  out="docs/spirale", title="Spirale", tag="evidence-driven design",
  sub="An agent builds the project's specification in a loop: on every turn the riskiest open question is settled with evidence. At LCA the specification is ready and implementation proceeds by changes with OpenSpec.",
  q=[("1 · Choose", ["the riskiest open question", "risk exposure RE = P × I"]),
     ("2 · Fix the criterion", ["question, hypothesis, success threshold", "written before running, never changed after"]),
     ("3 · Gather evidence", ["inventory · research · prototype · differential", "minimal, synthetic data, time-boxed"]),
     ("4 · Judge and update", ["verdict against the criterion", "specification updated, one commit"])],
  start="draft 1", lca="LCA", lca_sub=["ready for", "implementation"],
  after=["then OpenSpec:", "change → code → IOC"],
  legend=[("start", "initial specification, every hypothesis marked [to verify]"),
          ("lco", "LCO: scope, principles and success conditions confirmed by the person"),
          ("rev", "commitment review: every 5 turns the person confirms or corrects the course")],
  cards=[
   ("Evidence before opinions", TEAL, [
     ("m", "[to verify]", "a hypothesis: it has a backlog entry"),
     ("m", "[verified: P-NNN]", "proven by a prototype, with measurements"),
     ("m", "[documented: source]", "checked on primary sources"),
     ("m", "[provisional]", "awaiting a decision of the person")]),
   ("Risk decides the work", VIOLET, [
     ("b", "RE = P × I", "chance the hypothesis is false × impact, each 1–3"),
     ("b", "A", "blocks others or RE ≥ 6: prototype or differential"),
     ("b", "B", "RE 3–4: research, a prototype if sources are not enough"),
     ("b", "C", "RE ≤ 2: a note, no prototype")]),
   ("Who decides", AMBER, [
     ("b", "Agent", "libraries, formats, structure, order of work, verdicts; asks nothing during a turn"),
     ("b", "Person", "scope, principles, success conditions, spending and credentials, reviews, merge"),
     ("b", "In between", "product questions are recorded with a recommendation and a provisional choice")]),
   ("The milestones", INK, [
     ("b", "LCO", "Life Cycle Objectives: scope, principles and success conditions agreed"),
     ("b", "LCA", "Life Cycle Architecture: no open A question · no unbacked [to verify] · every decision backed · end-to-end run with the production model · last review confirmed"),
     ("b", "IOC", "Initial Operational Capability: after LCA, with OpenSpec: every change in the plan archived · end-to-end run repeated on the product")]),
  ],
  art_title="Everything lives in versioned files",
  arts=[("specification", "principles, decisions"), ("state.md", "milestones, backlog, plan"),
        ("journal.md", "one entry per turn"), ("prototypes/NNN/", "code, OUTCOME.md"),
        ("reviews/R<NN>.md", "for the person"), ("openspec/", "changes, after LCA"),
        ("HANDOFF.md", "where work stopped")],
  foot="Boehm's spiral, run by an agent  ·  /loop /spirale  ·  github.com/scipioni/spirale"),
 "it": dict(
  out="it/docs/spirale", title="Spirale", tag="progettare per evidenze",
  sub="Un agente costruisce la specifica del progetto in ciclo: a ogni giro la questione aperta più rischiosa viene risolta con un'evidenza. A LCA la specifica è pronta e l'implementazione procede per change con OpenSpec.",
  q=[("1 · Scegli", ["la questione aperta più rischiosa", "esposizione al rischio RE = P × I"]),
     ("2 · Fissa il criterio", ["domanda, ipotesi, soglia di successo", "scritti prima di eseguire, mai cambiati dopo"]),
     ("3 · Raccogli l'evidenza", ["inventario · ricerca · prototipo · differenziale", "minimo, dati sintetici, tempo limitato"]),
     ("4 · Giudica e aggiorna", ["verdetto contro il criterio", "specifica aggiornata, un solo commit"])],
  start="bozza 1", lca="LCA", lca_sub=["pronta per", "l'implementazione"],
  after=["poi OpenSpec:", "change → codice → IOC"],
  legend=[("start", "specifica iniziale, ogni ipotesi marcata [da verificare]"),
          ("lco", "LCO: scopo, principi e condizioni di successo confermati dalla persona"),
          ("rev", "revisione d'impegno: ogni 5 giri la persona conferma o corregge la rotta")],
  cards=[
   ("Evidenze prima delle opinioni", TEAL, [
     ("m", "[da verificare]", "un'ipotesi: ha una voce di backlog"),
     ("m", "[verificato: P-NNN]", "provata da un prototipo, con misure"),
     ("m", "[documentato: fonte]", "controllata su fonti primarie"),
     ("m", "[provvisorio]", "in attesa di una decisione della persona")]),
   ("Il rischio decide il lavoro", VIOLET, [
     ("b", "RE = P × I", "probabilità che l'ipotesi sia falsa × impatto, da 1 a 3"),
     ("b", "A", "blocca altre voci o RE ≥ 6: prototipo o differenziale"),
     ("b", "B", "RE 3–4: ricerca, prototipo se le fonti non bastano"),
     ("b", "C", "RE ≤ 2: un'annotazione, nessun prototipo")]),
   ("Chi decide", AMBER, [
     ("b", "Agente", "librerie, formati, struttura, ordine del lavoro, verdetti; non fa domande durante un giro"),
     ("b", "Persona", "scopo, principi, condizioni di successo, spese e credenziali, revisioni, merge"),
     ("b", "In mezzo", "le questioni di prodotto si registrano con una raccomandazione e una scelta provvisoria")]),
   ("I traguardi", INK, [
     ("b", "LCO", "Life Cycle Objectives, obiettivi: scopo, principi e condizioni di successo concordati"),
     ("b", "LCA", "Life Cycle Architecture, architettura: nessuna questione A aperta · nessun [da verificare] scoperto · ogni decisione coperta · prova completa con il modello di produzione · ultima revisione confermata"),
     ("b", "IOC", "Initial Operational Capability, prima operatività: dopo LCA, con OpenSpec: ogni change del piano archiviata · prova completa ripetuta sul prodotto")]),
  ],
  art_title="Tutto vive in file versionati",
  arts=[("specifica", "principi, decisioni"), ("stato.md", "traguardi, backlog, piano"),
        ("diario.md", "una voce per giro"), ("prototipi/NNN/", "codice ed ESITO.md"),
        ("revisioni/R<NN>.md", "per la persona"), ("openspec/", "change, dopo LCA"),
        ("HANDOFF.md", "dove ci si è fermati")],
  foot="La spirale di Boehm, eseguita da un agente  ·  /loop /spirale  ·  github.com/scipioni/spirale"),
}

e = html.escape

def wrap(text, width, size, bold=False):
    """Greedy wrap by an estimated average glyph width."""
    cw = size * (0.60 if bold else 0.545)
    out, line = [], ""
    for word in text.split(" "):
        cand = (line + " " + word).strip()
        if len(cand) * cw > width and line:
            out.append(line); line = word
        else:
            line = cand
    return out + [line]

def text(x, y, s, size=11, fill=INK, weight=400, anchor="start", family=FONT, extra=""):
    return (f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' fill='{fill}' font-weight='{weight}' "
            f"text-anchor='{anchor}' font-family=\"{family}\" {extra}>{e(s)}</text>")

def spiral(cx, cy, r0, r1, turns, phi0=math.pi, n=420):
    pts = []
    for i in range(n + 1):
        th = turns * 2 * math.pi * i / n
        r = r0 + (r1 - r0) * i / n
        pts.append((cx + r * math.cos(th + phi0), cy + r * math.sin(th + phi0)))
    return pts

def at(cx, cy, r0, r1, turns, frac, phi0=math.pi):
    th = turns * 2 * math.pi * frac
    r = r0 + (r1 - r0) * frac
    return cx + r * math.cos(th + phi0), cy + r * math.sin(th + phi0)

def build(lang):
    t = T[lang]; o = []
    o.append(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {W} {H}' width='{W}' height='{H}' role='img' aria-label='{e(t['title'])}: {e(t['tag'])}'>")
    o.append(f"<defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#c4b5fd'/><stop offset='1' stop-color='{VIOLET}'/></linearGradient>"
             f"<marker id='ar' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='5' markerHeight='5' orient='auto'><path d='M0 0L10 5L0 10z' fill='{VIOLET}'/></marker></defs>")
    o.append(f"<rect width='{W}' height='{H}' fill='#ffffff'/>")
    # header
    o.append(text(36, 62, t["title"], 40, INK, 700))
    o.append(text(214, 62, t["tag"], 20, VIOLET, 600))
    for i, l in enumerate(wrap(t["sub"], 600, 12)):
        o.append(text(486, 42 + i * 16, l, 12, MUTE))
    o.append(f"<line x1='36' y1='84' x2='{W-36}' y2='84' stroke='{RULE}'/>")
    # spiral panel
    px, py, pw, ph = 36, 100, 570, 548
    o.append(f"<rect x='{px}' y='{py}' width='{pw}' height='{ph}' rx='14' fill='#faf5ff' stroke='#ddd6fe'/>")
    cx, cy, r0, r1, turns = px + pw / 2 - 28, py + 258, 24, 176, 3.5
    o.append(f"<line x1='{px+24}' y1='{cy}' x2='{px+pw-24}' y2='{cy}' stroke='#ddd6fe' stroke-dasharray='3 5'/>")
    o.append(f"<line x1='{cx}' y1='{py+56}' x2='{cx}' y2='{py+460}' stroke='#ddd6fe' stroke-dasharray='3 5'/>")
    pts = spiral(cx, cy, r0, r1, turns)
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    o.append(f"<path d='{d}' fill='none' stroke='url(#g)' stroke-width='6' stroke-linecap='round'/>")
    ex, ey = pts[-1]
    o.append(f"<path d='M{ex:.1f} {ey:.1f} L{ex+34:.1f} {ey:.1f}' stroke='{VIOLET}' stroke-width='6' marker-end='url(#ar)' fill='none'/>")
    # start, LCO, reviews, LCA
    o.append(f"<circle cx='{cx}' cy='{cy}' r='20' fill='#ffffff' stroke='{VIOLET}' stroke-width='2'/>")
    o.append(text(cx, cy + 3.5, t["start"], 9.5, VIOLET, 700, "middle"))
    lx, ly = at(cx, cy, r0, r1, turns, 0.5 / turns)
    o.append(f"<rect x='{lx-7:.1f}' y='{ly-7:.1f}' width='14' height='14' transform='rotate(45 {lx:.1f} {ly:.1f})' fill='{TEAL}' stroke='#fff' stroke-width='2'/>")
    for k in (1, 2, 3):
        rx_, ry_ = at(cx, cy, r0, r1, turns, k / turns)
        o.append(f"<circle cx='{rx_:.1f}' cy='{ry_:.1f}' r='9' fill='{AMBER}' stroke='#fff' stroke-width='2'/>")
        o.append(text(rx_, ry_ + 3.2, "R", 9, "#ffffff", 700, "middle"))
    fx = ex + 44
    o.append(f"<rect x='{fx:.1f}' y='{ey-15:.1f}' width='58' height='30' rx='15' fill='{INK}'/>")
    o.append(text(fx + 29, ey + 5, t["lca"], 14, "#ffffff", 700, "middle"))
    for i, l in enumerate(t["lca_sub"]):
        o.append(text(fx + 29, ey + 32 + i * 13, l, 10, INK, 600, "middle"))
    for i, l in enumerate(t["after"]):
        o.append(text(fx + 29, ey + 66 + i * 13, l, 10, TEAL, 600 if i else 400, "middle"))
    # quadrant labels (clockwise from top-left)
    pos = [(px + 22, py + 30, "start"), (px + pw - 22, py + 30, "end"),
           (px + pw - 22, py + 432, "end"), (px + 22, py + 432, "start")]
    for (title, lines), (x, y, anc) in zip(t["q"], pos):
        o.append(text(x, y, title, 15, VIOLET, 700, anc))
        for i, l in enumerate(lines):
            o.append(text(x, y + 17 + i * 14, l, 10.5, INK if i == 0 else MUTE, 400, anc))
    # legend
    ly0 = py + 494
    o.append(f"<line x1='{px+22}' y1='{ly0-16}' x2='{px+pw-22}' y2='{ly0-16}' stroke='#ddd6fe'/>")
    for i, (kind, lab) in enumerate(t["legend"]):
        y = ly0 + i * 17; x = px + 30
        if kind == "start":
            o.append(f"<circle cx='{x}' cy='{y-3.5}' r='6' fill='#fff' stroke='{VIOLET}' stroke-width='2'/>")
        elif kind == "lco":
            o.append(f"<rect x='{x-5}' y='{y-8.5}' width='10' height='10' transform='rotate(45 {x} {y-3.5})' fill='{TEAL}'/>")
        else:
            o.append(f"<circle cx='{x}' cy='{y-3.5}' r='6.5' fill='{AMBER}'/>")
            o.append(text(x, y - 0.8, "R", 7.5, "#fff", 700, "middle"))
        o.append(text(x + 16, y, lab, 10.5, INK))
    # cards
    kx, kw, y = 624, W - 36 - 624, 100
    for title, color, rows in t["cards"]:
        body = []; yy = 43
        for kind, key, val in rows:
            keyw = 150 if kind == "m" else 78
            ls = wrap(val, kw - 32 - keyw - 6, 10.5)
            body.append((kind, key, ls, yy, keyw)); yy += max(1, len(ls)) * 13.5 + 4
        hgt = yy + 4
        o.append(f"<rect x='{kx}' y='{y}' width='{kw}' height='{hgt:.1f}' rx='10' fill='#ffffff' stroke='{RULE}'/>")
        o.append(f"<rect x='{kx}' y='{y}' width='5' height='{hgt:.1f}' rx='2.5' fill='{color}'/>")
        o.append(text(kx + 18, y + 24, title, 14, color, 700))
        for kind, key, ls, yy, keyw in body:
            if kind == "m":
                o.append(text(kx + 18, y + yy, key, 10, color, 600, family=MONO))
            else:
                o.append(text(kx + 18, y + yy, key, 10.5, INK, 700))
            for i, l in enumerate(ls):
                o.append(text(kx + 18 + keyw, y + yy + i * 13.5, l, 10.5, INK if kind == "b" else MUTE))
        y += hgt + 6
    cards_bottom = y - 6
    # artifacts
    ay = 690
    o.append(text(36, ay + 4, t["art_title"], 12, INK, 700))
    n = len(t["arts"]); gap = 8; aw = (W - 72 - gap * (n - 1)) / n
    for i, (name, desc) in enumerate(t["arts"]):
        x = 36 + i * (aw + gap)
        o.append(f"<rect x='{x:.1f}' y='{ay+14}' width='{aw:.1f}' height='48' rx='8' fill='#f9fafb' stroke='{RULE}'/>")
        o.append(text(x + 10, ay + 34, name, 10.5, VIOLET, 600, family=MONO))
        o.append(text(x + 10, ay + 50, desc, 9.5, MUTE))
    o.append(text(W / 2, 770, t["foot"], 10.5, MUTE, 400, "middle"))
    o.append("</svg>")
    assert cards_bottom <= ay - 16, (lang, cards_bottom)
    return "\n".join(o)

for lang in T:
    svg = build(lang)
    base = ROOT / T[lang]["out"]
    base.parent.mkdir(parents=True, exist_ok=True)
    base.with_suffix(".svg").write_text(svg + "\n")
    page = (f"<!doctype html><html><head><meta charset='utf-8'><style>@page{{size:A4 landscape;margin:0}}"
            f"html,body{{margin:0}}svg{{display:block;width:297mm;height:210mm}}</style></head><body>{svg}</body></html>")
    tmp = base.with_suffix(".html"); tmp.write_text(page)
    subprocess.run(["chromium", "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={base.with_suffix('.pdf')}", str(tmp)], check=True, capture_output=True)
    tmp.unlink()
    print(base.with_suffix(".pdf"))
