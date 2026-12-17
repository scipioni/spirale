#!/usr/bin/env python3
"""Builds the one-page schema of the method (A4 landscape) in English and
Italian: docs/spirale.svg + .pdf and it/docs/spirale.svg + .pdf; and the richer
one on A3 (a3.py): docs/spirale-a3.pdf and it/docs/spirale-a3.pdf, with the
same version and date.
Needs chromium for the PDFs:  python3 docs/schema/build.py"""
import math, pathlib, subprocess, html, sys
sys.dont_write_bytecode = True
import a3

# Bump these when the content of the schemas changes: A4 and A3 share them.
VERSION = "1.15"
DATE = (2026, 12, 17)
MONTHS = {"en": "January February March April May June July August September October November December".split(),
          "it": "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split()}

ROOT = pathlib.Path(__file__).resolve().parents[2]
W, H = 1123, 794
INK, MUTE, RULE = "#111827", "#6b7280", "#e5e7eb"
VIOLET, VIOLET_L, AMBER, TEAL = "#6d28d9", "#ede9fe", "#b45309", "#0f766e"
FONT = "'Noto Sans', Inter, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'Noto Sans Mono', 'DejaVu Sans Mono', Menlo, Consolas, monospace"

T = {
 "en": dict(
  out="docs/spirale", title="Spirale", tag="evidence-driven design",
  sub="Before any code is written, an agent verifies the technical choices one at a time, with evidence. Once the specification is ready, the code is written change by change with OpenSpec.",
  p1=dict(label="PHASE 1 · SPECIFICATION", title="The spiral: deciding the architecture with evidence",
          facts=["**Question** which architecture holds?   **Proof** a throwaway prototype",
                 "**Writes** specification, journal, prototypes   **Does not touch** openspec/, product code"]),
  steps=[("1 · Choose", "the riskiest open question (Q) in the backlog: risk RE = Prob. × Imp."),
         ("2 · Fix the criterion", "threshold written before the run, never changed; reviewed first for a milestone"),
         ("3 · Gather evidence", "a minimal prototype, primary sources, or a comparison with the old system"),
         ("4 · Judge and update", "each point yes or no, confirmed only if all are; independent check and its scope; decision (D) in the spec; one commit")],
  start="draft 1", lca="LCA", lca_sub=["spec", "ready"], back="back",
  legend=[("start", "draft 1: hypotheses marked [to verify]"), ("lco", "LCO milestone"),
          ("rev", "commitment review: every 5 turns, or 3 changes after LCA, the person confirms")],
  p2=dict(label="PHASE 2 · IMPLEMENTATION", title="OpenSpec: building the product, one change at a time",
          facts=["**Question** what must this change do?   **Proof** scenarios checked by the tests",
                 "**Writes** openspec/, product code   **Does not touch** scope, principles, decisions D"]),
  chain=["plan", "proposal", "specs", "design", "code", "archive"], each="for every change in the plan",
   rows=[("Plan", "ordered list of changes in state.md: each one says which D, Q and success conditions it covers; kept coherent at every review and before each proposal; the person confirms it"),
         ("Proposal", "cites the D, P and Q it implements; does not reopen proven choices"),
         ("Specs", "requirements and scenarios a test can check"),
         ("Design", "takes the choices from the specification and the OUTCOME.md files, cited"),
        ("Code", "written from the specs, not copied from prototypes; on archive the specification is corrected wherever the code departed from it")],
  ret_title="Back to the spiral: a change stops when it runs into",
  ret=[("a technical doubt the design cannot settle", "a Q entry and one turn of /spirale"),
       ("a principle P or a decision D that does not hold", "LCA reopened, or a new increment"),
       ("a product choice", "a U question for the person")],
  miles=[("LCO", "Life Cycle Objectives", "Objectives agreed: scope, principles, out of scope and success conditions, confirmed by the person."),
         ("LCA", "Life Cycle Architecture", "Ready for code: no open A question · no [to verify] without a Q entry or accepted risk · every D backed · end-to-end run with the production model on the declared bench, confirmed and checked on validation data, or accepted risks · last review confirmed."),
         ("IOC", "Initial Operational Capability", "Product working: every change in the plan archived · no open A question · end-to-end run on the product · success conditions measured · usage test · confirmed by the person.")],
  cards=[
   ("Evidence before opinions", VIOLET, 128, "Every technical statement in the specification carries a marker", [
     ("m", "[to verify]", "a hypothesis, with a Q entry in the backlog"),
     ("m", "[verified: P-NNN]", "proven by prototype NNN, with measurements"),
     ("m", "[documented: source]", "checked on primary sources"),
     ("m", "[provisional]", "awaits a decision of the person")]),
    ("Risk decides the work", VIOLET, 60, "Every question Q has a priority", [
      ("b", "RE", "Prob. × Imp.: chance the hypothesis is false × impact on the specification, each 1 to 3"),
      ("b", "priority A", "blocks other entries or a milestone criterion or RE ≥ 6: prototype or comparison"),
     ("b", "priority B", "RE 3–4: research, a prototype if sources are not enough"),
     ("b", "priority C", "RE ≤ 2: a note, no prototype")]),
   ("Who decides", AMBER, 70, "The agent asks nothing during a turn", [
     ("b", "Agent", "technical choices: libraries, formats, structure, order of work, verdicts"),
     ("b", "Person", "scope, principles, success conditions, spending, credentials, reviews, merge"),
     ("b", "In between", "product choices: a U question with a recommendation and a provisional choice")]),
  ],
  art_title="Everything lives in versioned files",
  codes=["Codes", [("Q", "open question"), ("D", "decision"), ("P", "principle"), ("U", "question for the person"),
                   ("P-NNN", "prototype"), ("R<NN>", "commitment review")]],
   arts=[("specification", "principles, decisions", 1), ("state.md", "milestones, backlog, plan", 1),
         ("state-archive.md", "closed entries", 1), ("journal.md", "entry per turn or event", 1),
         ("prototypes/NNN/", "code, OUTCOME.md", 1), ("bench.csv", "data shared by prototypes", 1),
         ("reviews/R<NN>.md", "for the person", 1), ("check.py", "the mechanical check", 0),
         ("openspec/", "changes and specs", 2), ("HANDOFF.md", "where work stopped", 0)],
  foot="Boehm's spiral, run by an agent  ·  /loop /spirale  ·  github.com/scipioni/spirale"),
 "it": dict(
  out="it/docs/spirale", title="Spirale", tag="progettare per evidenze",
  sub="Prima di scrivere il codice, un agente verifica le scelte tecniche una alla volta, con le prove. Quando la specifica è pronta, il codice si scrive una change alla volta con OpenSpec.",
  p1=dict(label="FASE 1 · SPECIFICA", title="La spirale: decidere l'architettura con le prove",
          facts=["**Domanda** quale architettura regge?   **Prova** un prototipo usa e getta",
                 "**Scrive** specifica, diario, prototipi   **Non tocca** openspec/, codice del prodotto"]),
  steps=[("1 · Scegli", "la questione aperta (Q) più rischiosa del backlog: rischio RE = Prob. × Imp."),
         ("2 · Fissa il criterio", "soglia scritta prima di eseguire, mai cambiata; rivista prima per un traguardo"),
         ("3 · Raccogli l'evidenza", "un prototipo minimo, fonti primarie o il confronto con il sistema da replicare"),
         ("4 · Giudica e aggiorna", "punti sì o no, confermata solo se tutti sì; verifica indipendente e sua portata; decisione (D) nella specifica; un commit")],
  start="bozza 1", lca="LCA", lca_sub=["specifica", "pronta"], back="ritorno",
  legend=[("start", "bozza 1: ipotesi marcate [da verificare]"), ("lco", "traguardo LCO"),
          ("rev", "revisione d'impegno: ogni 5 giri, o ogni 3 change dopo LCA, la persona conferma")],
  p2=dict(label="FASE 2 · IMPLEMENTAZIONE", title="OpenSpec: costruire il prodotto, una change alla volta",
          facts=["**Domanda** cosa deve fare questa change?   **Prova** scenari verificati dai test",
                 "**Scrive** openspec/, codice del prodotto   **Non tocca** scopo, principi, decisioni D"]),
  chain=["piano", "proposta", "specifiche", "design", "codice", "archivio"], each="per ogni change del piano",
   rows=[("Piano", "elenco ordinato delle change in stato.md: ognuna dice quali D, Q e condizioni di successo copre; mantenuto coerente a ogni revisione e prima di ogni proposta; lo conferma la persona"),
        ("Proposta", "cita le D, i P e le Q che implementa; non riapre scelte già provate"),
        ("Specifiche", "requisiti e scenari che un test può verificare"),
        ("Design", "riprende le scelte dalla specifica e dagli ESITO.md, citandoli"),
        ("Codice", "scritto dalle specifiche, non copiato dai prototipi; all'archiviazione la specifica si corregge dove il codice se n'è discostato")],
  ret_title="Ritorno alla spirale: una change si ferma se incontra",
  ret=[("un'incertezza tecnica che il design non chiude", "voce Q e un giro di /spirale"),
       ("un principio P o una decisione D che non regge", "LCA riaperto, o un nuovo incremento"),
       ("una scelta di prodotto", "domanda U per la persona")],
  miles=[("LCO", "Life Cycle Objectives", "Obiettivi concordati: scopo, principi, fuori ambito e condizioni di successo, confermati dalla persona."),
         ("LCA", "Life Cycle Architecture", "Pronta per il codice: nessuna voce A aperta · ogni [da verificare] con voce Q o rischio accettato · ogni D coperta · prova end-to-end col modello di produzione sul banco dichiarato, confermata su dati di verifica, o rischi accettati · ultima revisione confermata."),
         ("IOC", "Initial Operational Capability", "Prodotto funzionante: ogni change del piano archiviata · nessuna voce A aperta · prova end-to-end sul prodotto · condizioni di successo misurate · prova d'uso · conferma della persona.")],
  cards=[
   ("Evidenze prima delle opinioni", VIOLET, 128, "Ogni affermazione tecnica della specifica porta un marcatore", [
     ("m", "[da verificare]", "un'ipotesi, con una voce Q nel backlog"),
     ("m", "[verificato: P-NNN]", "provata dal prototipo NNN, con misure"),
     ("m", "[documentato: fonte]", "controllata su fonti primarie"),
     ("m", "[provvisorio]", "attende una decisione della persona")]),
    ("Il rischio decide il lavoro", VIOLET, 60, "Ogni questione Q ha una priorità", [
      ("b", "RE", "Prob. × Imp.: probabilità che l'ipotesi sia falsa × impatto sulla specifica, da 1 a 3"),
      ("b", "priorità A", "blocca altre voci o un criterio del traguardo o RE ≥ 6: prototipo o confronto"),
     ("b", "priorità B", "RE 3–4: ricerca, prototipo se le fonti non bastano"),
     ("b", "priorità C", "RE ≤ 2: un'annotazione, nessun prototipo")]),
   ("Chi decide", AMBER, 70, "L'agente non fa domande durante un giro", [
     ("b", "Agente", "scelte tecniche: librerie, formati, struttura, ordine del lavoro, verdetti"),
     ("b", "Persona", "scopo, principi, condizioni di successo, spese, credenziali, revisioni, merge"),
     ("b", "In mezzo", "scelte di prodotto: domanda U con una raccomandazione e una scelta provvisoria")]),
  ],
  art_title="Tutto vive in file versionati",
  codes=["Sigle", [("Q", "questione aperta"), ("D", "decisione"), ("P", "principio"), ("U", "domanda per la persona"),
                   ("P-NNN", "prototipo"), ("R<NN>", "revisione d'impegno")]],
   arts=[("specifica", "principi, decisioni", 1), ("stato.md", "traguardi, backlog, piano", 1),
         ("stato-archivio.md", "voci chiuse", 1), ("diario.md", "voce per giro o evento", 1),
         ("prototipi/NNN/", "codice ed ESITO.md", 1), ("banco.csv", "dati per più prototipi", 1),
         ("revisioni/R<NN>.md", "per la persona", 1), ("controlla.py", "controllo meccanico", 0),
         ("openspec/", "change e specifiche", 2), ("HANDOFF.md", "dove ci si è fermati", 0)],
  foot="La spirale di Boehm, eseguita da un agente  ·  /loop /spirale  ·  github.com/scipioni/spirale"),
}

e = html.escape

def tw(s, size, bold=False):
    """Estimated text width: average glyph width of Noto Sans, with a small margin."""
    return len(s) * size * (0.535 if bold else 0.50)

def wrap(text, width, size, bold=False):
    """Greedy wrap by the estimated width."""
    out, line = [], ""
    for word in text.split(" "):
        cand = (line + " " + word).strip()
        if tw(cand, size, bold) > width and line:
            out.append(line); line = word
        else:
            line = cand
    return out + [line]

def text(x, y, s, size=11, fill=INK, weight=400, anchor="start", family=FONT, extra=""):
    return (f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' fill='{fill}' font-weight='{weight}' "
            f"text-anchor='{anchor}' font-family=\"{family}\" {extra}>{e(s)}</text>")

def rich(x, y, s, size=10.5, fill=MUTE, strong=INK, anchor="start"):
    """One line of text; **segments** are bold and darker."""
    spans = "".join(f"<tspan font-weight='700' fill='{strong}'>{e(p)}</tspan>" if i % 2 else e(p)
                    for i, p in enumerate(s.split("**")))
    return (f"<text x='{x:.1f}' y='{y:.1f}' font-size='{size}' fill='{fill}' text-anchor='{anchor}' "
            f"font-family=\"{FONT}\" xml:space='preserve'>{spans}</text>")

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

def pill(x, y, w, h, label, size=11):
    return (f"<rect x='{x:.1f}' y='{y:.1f}' width='{w}' height='{h}' rx='{h/2}' fill='{INK}'/>"
            + text(x + w / 2, y + h / 2 + size * 0.36, label, size, "#ffffff", 700, "middle"))

def panel_head(o, x, y, d, color):
    o.append(text(x, y + 21, d["label"], 9.5, color, 700, extra="letter-spacing='0.8'"))
    o.append(text(x, y + 41, d["title"], 15, INK, 700))
    for i, f in enumerate(d["facts"]):
        o.append(rich(x, y + 58 + i * 14, f))

def stamp_of(lang):
    return f"{DATE[2]} {MONTHS[lang][DATE[1] - 1]} {DATE[0]}"

def build(lang):
    t = T[lang]; o = []
    stamp = stamp_of(lang)
    o.append(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {W} {H}' width='{W}' height='{H}' role='img' aria-label='{e(t['title'])}: {e(t['tag'])}, v{VERSION}'>")
    o.append(f"<defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#c4b5fd'/><stop offset='1' stop-color='{VIOLET}'/></linearGradient>"
             f"<marker id='ar' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='4' markerHeight='4' orient='auto'><path d='M0 0L10 5L0 10z' fill='{VIOLET}'/></marker>"
             f"<marker id='at' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='6' markerHeight='6' orient='auto'><path d='M0 0L10 5L0 10z' fill='{TEAL}'/></marker></defs>")
    o.append(f"<rect width='{W}' height='{H}' fill='#ffffff'/>")
    L, R = 36, W - 36
    # header: title, tagline, one-paragraph summary, version and date
    o.append(text(L, 54, t["title"], 36, INK, 700))
    o.append(text(L + 160, 54, t["tag"], 19, VIOLET, 600))
    for i, l in enumerate(wrap(t["sub"], 470, 12)):
        o.append(text(480, 30 + i * 15.5, l, 12, MUTE))
    o.append(text(R, 38, f"v{VERSION}", 15, INK, 700, "end"))
    o.append(text(R, 54, stamp, 10.5, MUTE, 400, "end"))
    o.append(f"<line x1='{L}' y1='72' x2='{R}' y2='72' stroke='{RULE}'/>")

    # ---- phase 1: the spiral ----
    py, PH = 84, 334
    x1, w1, x2 = L, 476, 584
    w2 = R - x2
    o.append(f"<rect x='{x1}' y='{py}' width='{w1}' height='{PH}' rx='14' fill='#faf5ff' stroke='#ddd6fe'/>")
    panel_head(o, x1 + 18, py, t["p1"], VIOLET)
    sy = py + 94
    for i, (title, body) in enumerate(t["steps"]):
        y = sy + i * 48
        o.append(text(x1 + 18, y, title, 12.5, VIOLET, 700))
        ls = wrap(body, 226, 10.5)
        assert len(ls) <= (3 if i == len(t["steps"]) - 1 else 2), (lang, title, ls)
        for j, l in enumerate(ls):
            o.append(text(x1 + 18, y + 15 + j * 13, l, 10.5, INK))
    cx, cy, r0, r1, turns = x1 + w1 - 124, py + 185, 24, 84, 2.5
    o.append(f"<line x1='{cx-100}' y1='{cy}' x2='{cx+84}' y2='{cy}' stroke='#ddd6fe' stroke-dasharray='3 5'/>")
    o.append(f"<line x1='{cx}' y1='{cy-98}' x2='{cx}' y2='{cy+98}' stroke='#ddd6fe' stroke-dasharray='3 5'/>")
    for n, (dx, dy) in enumerate([(-1, -1), (1, -1), (1, 1), (-1, 1)], 1):   # the four steps, clockwise
        qx, qy = cx + dx * 80, cy + dy * 80
        o.append(f"<circle cx='{qx}' cy='{qy}' r='9' fill='#ffffff' stroke='#c4b5fd'/>")
        o.append(text(qx, qy + 3.6, str(n), 10, VIOLET, 700, "middle"))
    pts = spiral(cx, cy, r0, r1, turns)
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    o.append(f"<path d='{d}' fill='none' stroke='url(#g)' stroke-width='5' stroke-linecap='round'/>")
    ex, ey = pts[-1]
    o.append(f"<path d='M{ex:.1f} {ey:.1f} L{x2-5:.1f} {ey:.1f}' stroke='{VIOLET}' stroke-width='5' marker-end='url(#ar)' fill='none'/>")
    o.append(f"<circle cx='{cx}' cy='{cy}' r='19' fill='#ffffff' stroke='{VIOLET}' stroke-width='2'/>")
    o.append(text(cx, cy + 3.2, t["start"], 8.5, VIOLET, 700, "middle"))
    lx, ly = at(cx, cy, r0, r1, turns, 0.5 / turns)
    o.append(f"<rect x='{lx-6:.1f}' y='{ly-6:.1f}' width='12' height='12' transform='rotate(45 {lx:.1f} {ly:.1f})' fill='{INK}' stroke='#fff' stroke-width='2'/>")
    for k in (1, 2):
        rx_, ry_ = at(cx, cy, r0, r1, turns, k / turns)
        o.append(f"<circle cx='{rx_:.1f}' cy='{ry_:.1f}' r='8' fill='{AMBER}' stroke='#fff' stroke-width='2'/>")
        o.append(text(rx_, ry_ + 3, "R", 8.5, "#ffffff", 700, "middle"))
    # LCA between the two phases, and the way back
    gx = (x1 + w1 + x2) / 2
    o.append(pill(gx - 35, ey - 13, 46, 26, t["lca"], 13))
    for i, l in enumerate(t["lca_sub"]):
        o.append(text(gx - 12, ey + 27 + i * 12, l, 9.5, INK, 600, "middle"))
    by = py + PH - 46
    o.append(f"<path d='M{x2-3} {by} L{x1+w1+5} {by}' stroke='{TEAL}' stroke-width='1.6' stroke-dasharray='4 3' marker-end='url(#at)' fill='none'/>")
    o.append(text(gx, by - 7, t["back"], 9.5, TEAL, 600, "middle"))
    # legend of the spiral
    gy = py + PH - 44
    o.append(f"<line x1='{x1+18}' y1='{gy}' x2='{x1+w1-18}' y2='{gy}' stroke='#ddd6fe'/>")
    lg = dict(t["legend"]); x = x1 + 25; y = gy + 17
    o.append(f"<circle cx='{x}' cy='{y-3.5}' r='5.5' fill='#fff' stroke='{VIOLET}' stroke-width='2'/>")
    o.append(text(x + 13, y, lg["start"], 10.5, INK))
    x += 13 + tw(lg["start"], 10.5) + 22
    o.append(f"<rect x='{x-4.5:.1f}' y='{y-8}' width='9' height='9' transform='rotate(45 {x:.1f} {y-3.5})' fill='{INK}'/>")
    o.append(text(x + 13, y, lg["lco"], 10.5, INK))
    assert x + 13 + tw(lg["lco"], 10.5) <= x1 + w1 - 14, (lang, "legend")
    x = x1 + 25; y += 16
    o.append(f"<circle cx='{x}' cy='{y-3.5}' r='6.5' fill='{AMBER}'/>")
    o.append(text(x, y - 0.8, "R", 7.5, "#fff", 700, "middle"))
    o.append(text(x + 13, y, lg["rev"], 10.5, INK))
    assert x + 13 + tw(lg["rev"], 10.5) <= x1 + w1 - 14, (lang, "legend rev")

    # ---- phase 2: OpenSpec ----
    o.append(f"<rect x='{x2}' y='{py}' width='{w2}' height='{PH}' rx='14' fill='#f0fdfa' stroke='#99f6e4'/>")
    ix, iw = x2 + 18, w2 - 36
    panel_head(o, ix, py, t["p2"], TEAL)
    # the chain of one change
    chips = [(c, tw(c, 10, True) + 16) for c in t["chain"]] + [("IOC", 40)]
    gap = (iw - sum(w for _, w in chips)) / (len(chips) - 1)
    assert gap >= 15, (lang, "chain", gap)
    ky, x = py + 106, ix
    xs = []
    for c, w in chips:
        xs.append((x, w)); x += w + gap
    g0, g1 = xs[1][0] - 5, xs[-2][0] + xs[-2][1] + 5
    o.append(f"<rect x='{g0:.1f}' y='{ky-5}' width='{g1-g0:.1f}' height='32' rx='8' fill='none' stroke='{TEAL}' stroke-dasharray='3 3'/>")
    o.append(text((g0 + g1) / 2, ky - 10, t["each"], 9.5, TEAL, 600, "middle"))
    for i, ((c, _), (x, w)) in enumerate(zip(chips, xs)):
        if c == "IOC":
            o.append(pill(x, ky, w, 22, c, 11))
        else:
            o.append(f"<rect x='{x:.1f}' y='{ky}' width='{w:.1f}' height='22' rx='6' fill='#ffffff' stroke='{TEAL}'/>")
            o.append(text(x + w / 2, ky + 14.6, c, 10, TEAL, 700, "middle"))
        if i:
            px_, pw_ = xs[i - 1]
            a0, a1 = px_ + pw_ + 2, x - 3
            o.append(f"<path d='M{a0:.1f} {ky+11} L{a1:.1f} {ky+11}' stroke='{TEAL}' stroke-width='1.3' marker-end='url(#at)' fill='none'/>")
    # what each step holds
    y = py + 152
    for key, val in t["rows"]:
        o.append(text(ix, y, key, 10.5, INK, 700))
        ls = wrap(val, iw - 74, 10.5)
        for i, l in enumerate(ls):
            o.append(text(ix + 74, y + i * 13.5, l, 10.5, INK))
        y += len(ls) * 13.5 + 3
    # back to the spiral
    ry = py + PH - 62
    assert y <= ry + 9.5, (lang, "rows", y, ry)
    o.append(f"<line x1='{ix}' y1='{ry}' x2='{ix+iw}' y2='{ry}' stroke='#99f6e4'/>")
    o.append(text(ix, ry + 16, t["ret_title"], 10.5, TEAL, 700))
    cw_ = max(tw(a, 10.5) for a, _ in t["ret"]) + 10
    for i, (a, b) in enumerate(t["ret"]):
        yy = ry + 30 + i * 13.5
        o.append(text(ix, yy, a, 10.5, INK))
        o.append(text(ix + cw_, yy, "→", 10.5, TEAL, 700))
        o.append(text(ix + cw_ + 16, yy, b, 10.5, INK, 600))
        assert ix + cw_ + 16 + tw(b, 10.5) * 1.05 <= ix + iw + 6, (lang, "ret", a)

    # ---- milestones, in the order they are reached ----
    my, x = py + PH + 4, L
    mh = 0
    cells = []
    for (key, full, body), w in zip(t["miles"], (280, 460, R - L - 760)):
        ls = wrap(body, w - 30, 10.5)
        cells.append((x, w, key, full, ls)); mh = max(mh, 40 + len(ls) * 13.5)
        x += w + 10
    for x, w, key, full, ls in cells:
        o.append(f"<rect x='{x}' y='{my}' width='{w}' height='{mh:.1f}' rx='10' fill='#ffffff' stroke='{RULE}'/>")
        o.append(pill(x + 14, my + 10, 42, 20, key, 11))
        o.append(text(x + 64, my + 24.5, full, 12, INK, 700))
        for i, l in enumerate(ls):
            o.append(text(x + 15, my + 47 + i * 13.5, l, 10.5, INK))

    # ---- rules of the method ----
    ky0, x, kh = my + mh + 4, L, 0
    laid = []
    for (title, color, keyw, intro, rows), w in zip(t["cards"], (372, 330, R - L - 722)):
        body = []; yy = 55
        for kind, key, val in rows:
            ls = wrap(val, w - 32 - keyw, 10.5)
            body.append((kind, key, ls, yy)); yy += len(ls) * 13.5 + 4
        laid.append((x, w, title, color, keyw, body, intro)); kh = max(kh, yy + 2)
        x += w + 10
    for x, w, title, color, keyw, body, intro in laid:
        o.append(f"<rect x='{x}' y='{ky0:.1f}' width='{w}' height='{kh:.1f}' rx='10' fill='#ffffff' stroke='{RULE}'/>")
        o.append(f"<rect x='{x}' y='{ky0:.1f}' width='5' height='{kh:.1f}' rx='2.5' fill='{color}'/>")
        o.append(text(x + 18, ky0 + 22, title, 13.5, color, 700))
        o.append(text(x + 18, ky0 + 37, intro, 10.5, MUTE))
        for kind, key, ls, yy in body:
            if kind == "m":
                o.append(text(x + 18, ky0 + yy, key, 10, color, 600, family=MONO))
            else:
                o.append(text(x + 18, ky0 + yy, key, 10.5, INK, 700))
            for i, l in enumerate(ls):
                o.append(text(x + 18 + keyw, ky0 + yy + i * 13.5, l, 10.5, INK))
    cards_bottom = ky0 + kh

    # ---- files and codes ----
    ay = 705
    assert cards_bottom <= ay - 16, (lang, cards_bottom)
    o.append(text(L, ay, t["art_title"], 12, INK, 700))
    name, items = t["codes"]
    o.append(rich(R, ay, f"**{name}**   " + "  ·  ".join(f"**{k}** {v}" for k, v in items), 10.5, MUTE, INK, "end"))
    cols, gap = 5, 6; aw = (W - 72 - gap * (cols - 1)) / cols
    for i, (name, desc, phase) in enumerate(t["arts"]):
        x = L + (i % cols) * (aw + gap); y = ay + 9 + (i // cols) * 27
        nw = len(name) * 9.5 * 0.62
        assert 8 + nw + 8 + tw(desc, 9.5) * 1.05 <= aw - 6, (lang, "arts", name)
        o.append(f"<rect x='{x:.1f}' y='{y}' width='{aw:.1f}' height='22' rx='7' fill='#f9fafb' stroke='{RULE}'/>")
        o.append(text(x + 8, y + 14.5, name, 9.5, (MUTE, VIOLET, TEAL)[phase], 600, family=MONO))
        o.append(text(x + 8 + nw + 8, y + 14.5, desc, 9.5, MUTE))
    o.append(text(W / 2, 777, t["foot"], 10.5, MUTE, 400, "middle"))
    o.append("</svg>")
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
    print(*a3.render(lang, VERSION, stamp_of(lang), ROOT))
