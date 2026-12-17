// Scene a schema del video di Spirale per il motore promo-video (skill /promo-video, repo /lab/video-skill).
// Il caso d'uso è Kamelia: i prototipi vengono da prototipi.js (generato da dati.mjs sui 99 ESITO.md),
// le altre cifre da stato.md, git e dal rapporto efficacia-spirale-2026-12-14.md di Kamelia (vedi README).
import { prototipi } from './prototipi.js';

const COL = { confermata: '#34d399', parziale: '#f59e0b', smentita: '#f87171', inventario: '#94a3b8', inconcludente: '#94a3b8' };
const conta = (lista) => lista.reduce((a, p) => ((a[p.esito] = (a[p.esito] || 0) + 1), a), {});

function pos(e, x, y, extra = {}) { Object.assign(e.style, { left: x + 'px', top: y + 'px', ...extra }); return e; }

export const scenes = {
  // Una specifica scritta alla scrivania: ipotesi plausibili, quattro sono false (P-007, P-010, P-034, P-086).
  gancio(c, { $, gsap }) {
    const el = $('div', 'scene');
    const doc = pos($('div', 'sp-doc', el), 210, 200, { width: '1500px' });
    $('div', 'sp-doc-h', doc, '<span>architettura.md</span><span class="sp-dim">bozza 1 · scritta alla scrivania</span>');
    const righe = [
      ['La sandbox di DuckDB isola il processo dell\'agente', true],
      ['Il catalogo SQLite regge più processi sulla stessa macchina', false],
      ['SQL Server: ATTACH READ_ONLY blocca le scritture', true],
      ['Un modello locale vale Haiku sugli stessi banchi', true],
      ['Le procedure si scrivono in SQL, versionate in git', false],
      ['L\'esplorazione del catalogo regge 1500 tabelle', true],
    ];
    const rows = righe.map(([t, falsa]) => {
      const r = $('div', 'sp-row', doc, '<span class="t">' + t + '</span><span class="sp-mk amb">da verificare</span>');
      return { r, falsa };
    });
    const tl = gsap.timeline({ paused: true });
    tl.from(doc, { y: 40, opacity: 0, duration: 0.7, ease: 'expo.out' }, 0);
    rows.forEach(({ r }, i) => tl.from(r, { x: -40, opacity: 0, duration: 0.45, ease: 'expo.out' }, 0.4 + i * 0.28));
    let k = 0;
    rows.forEach(({ r, falsa }) => {
      if (!falsa) return;
      const at = 4.1 + k++ * 0.45;
      const x = $('div', 'sp-x', r, '✗ falsa');
      tl.from(x, { scale: 2.2, opacity: 0, duration: 0.35, ease: 'back.out(2)' }, at);
      tl.to(r.querySelector('.t'), { color: '#fca5a5', textDecoration: 'line-through', duration: 0.2 }, at);
    });
    tl.to(el, { opacity: 0, duration: 0.5 }, c.dur - 0.5);
    return { el, tl };
  },

  // Un giro della spirale in cinque passi; il contatore delle iterazioni di Kamelia sale fino a 131.
  giro(c, { $, gsap, svgEl, wire, drawIn }) {
    const el = $('div', 'scene');
    $('div', 'heading', el, 'Un giro, <span class="acc">una domanda</span>, un commit');
    const svg = svgEl(el);
    const cx = 960, cy = 600, R = 330;
    let d = 'M' + cx + ' ' + cy;
    for (let a = 0; a <= Math.PI * 7; a += 0.08) { const r = 10 + a * 11; d += ' L' + (cx + r * Math.cos(a)).toFixed(1) + ' ' + (cy + r * Math.sin(a)).toFixed(1); }
    const spir = wire(svg, d, { color: 'rgba(45,212,191,.55)', width: 3 });
    const ring = wire(svg, 'M' + (cx + R) + ' ' + cy + ' A' + R + ' ' + R + ' 0 1 1 ' + (cx + R - 0.1) + ' ' + (cy - 0.5), { color: 'rgba(139,92,246,.35)', width: 2, dash: '6 10' });
    const passi = [
      ['1 · Scelta', 'la domanda più rischiosa<br><b>RE = P × I</b>'],
      ['2 · Criterio', 'ipotesi e soglie<br><b>fissati prima</b>'],
      ['3 · Evidenza', 'prototipo usa e getta<br>fonte · differenziale'],
      ['4 · Verdetto', 'confermata · parziale<br>smentita · inconcludente'],
      ['5 · Specifica', 'marcatori, decisioni D<br>nuove domande Q'],
    ];
    const at = [0.8, 3.4, 7.8, 10.2, 12.2];
    const nodes = passi.map(([h, s], i) => {
      const a = -Math.PI / 2 + (i * 2 * Math.PI) / 5;
      const n = $('div', 'sp-step', el, '<div class="h">' + h + '</div><div class="s">' + s + '</div>');
      return pos(n, cx + R * Math.cos(a) - 150, cy + R * Math.sin(a) - 62);
    });
    const ctr = pos($('div', 'sp-ctr', el, '<div class="n">1</div><div class="l">iterazione</div>'), cx - 120, cy - 60);
    const tl = gsap.timeline({ paused: true });
    tl.from(el.querySelector('.heading'), { y: -30, opacity: 0, duration: 0.8, ease: 'expo.out' }, 0);
    drawIn(tl, ring, 0.3, 1.2);
    drawIn(tl, spir, 0.5, c.dur - 1.5);
    tl.from(ctr, { scale: 0.5, opacity: 0, duration: 0.6, ease: 'back.out(2)' }, 0.5);
    nodes.forEach((n, i) => {
      tl.from(n, { scale: 0.6, opacity: 0, duration: 0.55, ease: 'back.out(2)' }, at[i]);
      tl.to(n, { borderColor: '#2dd4bf', boxShadow: '0 0 40px rgba(45,212,191,.45)', duration: 0.3 }, at[i] + 0.1);
      if (i < 4) tl.to(n, { borderColor: 'rgba(255,255,255,.14)', boxShadow: '0 0 0 rgba(0,0,0,0)', duration: 0.5 }, at[i + 1]);
    });
    tl.to(el, { opacity: 0, duration: 0.5 }, c.dur - 0.5);
    const num = ctr.querySelector('.n');
    return { el, tl, update: (lt) => { const f = Math.max(0, Math.min(1, (lt - 1) / (c.dur - 2))); num.textContent = String(Math.max(1, Math.round(1 + 130 * f * f))); } };
  },

  // Il caso: Kamelia, con la sua architettura e le cifre del progetto.
  caso(c, { $, gsap }) {
    const el = $('div', 'scene');
    const head = pos($('div', 'sp-case', el,
      '<svg viewBox="0 0 100 100"><defs><linearGradient id="klg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e8508a"/><stop offset="1" stop-color="#8b5cf6"/></linearGradient></defs><rect x="6" y="6" width="88" height="88" rx="24" fill="url(#klg)"/><path d="M36 26 L36 74 M64 26 L38 52 L66 74" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>' +
      '<div><div class="k">IL CASO</div><div class="t">Kamelia</div><div class="s">business intelligence agentica e governata</div></div>'), 260, 170);
    const stack = ['DuckDB', 'DuckLake', 'PostgreSQL', 'MCP', 'PydanticAI', 'Podman', 'Headscale', 'React', 'Claude Haiku', 'OpenSpec'];
    const chips = stack.map((s, i) => pos($('div', 'sp-chip', el, s), 260 + (i % 5) * 284, 470 + Math.floor(i / 5) * 92));
    const stats = [['21', 'giorni'], ['457', 'commit'], ['131', 'iterazioni'], ['99', 'prototipi'], ['87', 'change archiviate']];
    const st = stats.map(([n, l], i) => pos($('div', 'sp-stat', el, '<div class="n">' + n + '</div><div class="l">' + l + '</div>'), 260 + i * 284, 720));
    const tl = gsap.timeline({ paused: true });
    tl.from(head, { x: -60, opacity: 0, duration: 0.8, ease: 'expo.out' }, 0.1);
    chips.forEach((e, i) => tl.from(e, { y: 30, opacity: 0, scale: 0.8, duration: 0.4, ease: 'back.out(2)' }, 1.4 + i * 0.16));
    st.forEach((e, i) => tl.from(e, { y: 40, opacity: 0, duration: 0.5, ease: 'expo.out' }, 3.6 + i * 0.3));
    tl.to(el, { opacity: 0, duration: 0.5 }, c.dur - 0.5);
    return { el, tl };
  },

  // Il muro dei 99 prototipi, colorati per verdetto, con i contatori che salgono.
  muro(c, { $, gsap }) {
    const el = $('div', 'scene');
    $('div', 'heading', el, '<span class="acc">99 prototipi</span> in 21 giorni');
    const grid = pos($('div', 'sp-grid', el), 90, 190);
    const t0 = 0.6, step = 5.6 / prototipi.length;
    const tiles = prototipi.map((p, i) => {
      const t = $('div', 'sp-tile', grid, '<div class="n">P-' + p.n + '</div><div class="s">' + p.slug.replace(/-/g, ' ') + '</div>');
      t.style.setProperty('--c', COL[p.esito]);
      return t;
    });
    const legend = [['confermata', 'confermati'], ['parziale', 'parziali'], ['smentita', 'smentiti'], ['inventario', 'inventari']];
    const tot = conta(prototipi);
    const side = pos($('div', 'sp-side', el), 1480, 230);
    const big = $('div', 'sp-bignum', side, '<div class="n">0</div><div class="l">prototipi</div>');
    const rowsEl = legend.map(([k, l]) => $('div', 'sp-leg', side, '<span class="dot" style="background:' + COL[k] + '"></span><span class="v">0</span><span class="l">' + l + '</span>'));
    const note = $('div', 'sp-note', side, 'Ogni «no» ha cambiato la specifica <b>prima</b> del codice.');
    const tl = gsap.timeline({ paused: true });
    tl.from(el.querySelector('.heading'), { y: -30, opacity: 0, duration: 0.8, ease: 'expo.out' }, 0);
    tl.from(side, { x: 60, opacity: 0, duration: 0.7, ease: 'expo.out' }, 0.3);
    tiles.forEach((t, i) => tl.from(t, { scale: 0.3, opacity: 0, duration: 0.35, ease: 'back.out(2.2)' }, t0 + i * step));
    // smentite in evidenza
    tl.to(tiles.filter((_, i) => prototipi[i].esito !== 'smentita'), { opacity: 0.28, duration: 0.6 }, 10.8);
    tl.to(tiles.filter((_, i) => prototipi[i].esito === 'smentita'), { scale: 1.08, boxShadow: '0 0 28px rgba(248,113,113,.75)', duration: 0.5 }, 10.8);
    tl.to(rowsEl.filter((_, i) => i !== 2), { opacity: 0.35, duration: 0.5 }, 10.8);
    tl.from(note, { y: 20, opacity: 0, duration: 0.6, ease: 'expo.out' }, 11.2);
    tl.to(el, { opacity: 0, duration: 0.5 }, c.dur - 0.5);
    const bigN = big.querySelector('.n');
    return {
      el, tl,
      update: (lt) => {
        const shown = Math.max(0, Math.min(prototipi.length, Math.floor((lt - t0) / step) + 1));
        bigN.textContent = String(shown);
        const cnt = conta(prototipi.slice(0, shown));
        legend.forEach(([k], i) => { rowsEl[i].querySelector('.v').textContent = String(cnt[k] || 0) + (shown === prototipi.length ? '' : ''); });
        void tot;
      },
    };
  },

  // Tutti i 99 nomi che scorrono; in primo piano tre prototipi che hanno deciso qualcosa.
  scorre(c, { $, gsap }) {
    const el = $('div', 'scene');
    const win = pos($('div', 'sp-list', el), 90, 90, { height: '900px' });
    const inner = $('div', 'sp-list-in', win);
    const all = prototipi.concat(prototipi.slice(0, 14));
    all.forEach((p) => $('div', 'sp-li', inner, '<span class="n">P-' + p.n + '</span><span class="s">' + p.slug + '</span><span class="v" style="color:' + COL[p.esito] + '">● ' + p.esito + '</span>'));
    const cards = [
      ['021', 'confermata', 'Un LLM vero, dall\'inizio alla fine', '72/72', 'celle uguali al golden', '3 esecuzioni su 3 con Claude Haiku, procedura a stati; chiede davanti all\'ambiguità, evita il join che moltiplica', 0.4],
      ['086', 'smentita', 'Esplorazione su larga scala', '0/18', 'sessioni corrette, soglia 15', 'gestionale da 1530 tabelle e 22 697 colonne: il banco precedente ne aveva 6', 7.4],
      ['074', 'smentita', 'Prova d\'uso dell\'interfaccia', '1/3', 'compiti riusciti dall\'utente', 'il prodotto aveva passato IOC il giorno prima: nascono la prova d\'uso e i due modi', 14.8],
    ];
    const ce = cards.map(([n, v, t, big, bl, s], i) => {
      const e = pos($('div', 'sp-card', el,
        '<div class="top"><span class="n">P-' + n + '</span><span class="v" style="background:' + COL[v] + '">' + v + '</span></div>' +
        '<div class="t">' + t + '</div><div class="big" style="color:' + COL[v] + '">' + big + '</div><div class="bl">' + bl + '</div><div class="s">' + s + '</div>'), 820, 200 + i * 0);
      return e;
    });
    const tl = gsap.timeline({ paused: true });
    tl.from(win, { x: -60, opacity: 0, duration: 0.7, ease: 'expo.out' }, 0);
    ce.forEach((e, i) => {
      const at = cards[i][6];
      tl.from(e, { x: 120, opacity: 0, rotateY: -25, duration: 0.7, ease: 'expo.out' }, at);
      tl.from(e.querySelector('.big'), { scale: 1.6, opacity: 0, duration: 0.6, ease: 'back.out(2)' }, at + 0.6);
      if (i < ce.length - 1) tl.to(e, { x: -40, y: -30, scale: 0.9, opacity: 0, duration: 0.6, ease: 'power2.in' }, cards[i + 1][6] - 0.5);
    });
    tl.to(el, { opacity: 0, duration: 0.5 }, c.dur - 0.5);
    const rowH = 48, total = prototipi.length * rowH;
    return { el, tl, update: (lt) => { inner.style.transform = 'translateY(' + (-((lt * 105) % total)) + 'px)'; } };
  },

  // Righe vere della specifica di Kamelia, ciascuna col suo marcatore.
  marcatori(c, { $, gsap }) {
    const el = $('div', 'scene');
    $('div', 'heading', el, 'Ogni affermazione dice <span class="acc">da dove viene</span>');
    const doc = pos($('div', 'sp-doc', el), 210, 230, { width: '1500px' });
    $('div', 'sp-doc-h', doc, '<span>kamelia / docs/architettura.md</span><span class="sp-dim">226 KB · decisioni D1–D126</span>');
    const righe = [
      ['Catalogo SQLite: più processi, stessa macchina', 'ok', 'verificato: P-006'],
      ['dev è un clone a copia zero di prod', 'ok', 'verificato: P-005'],
      ['Interrompere il processo podman non ferma il container', 'ok', 'verificato: P-020'],
      ['Migrazione del catalogo da SQLite a Postgres', 'ok', 'verificato: P-022'],
      ['Mai il catalogo su un filesystem di rete', 'vio', 'documentato: sqlite.org'],
      ['Cifratura a riposo con fscrypt presso il cliente', 'amb', 'da verificare: Q60'],
    ];
    const rows = righe.map(([t, k, m]) => $('div', 'sp-row', doc, '<span class="t">' + t + '</span><span class="sp-mk ' + k + '">' + m + '</span>'));
    const tl = gsap.timeline({ paused: true });
    tl.from(el.querySelector('.heading'), { y: -30, opacity: 0, duration: 0.8, ease: 'expo.out' }, 0);
    tl.from(doc, { y: 40, opacity: 0, duration: 0.7, ease: 'expo.out' }, 0.2);
    rows.forEach((r, i) => {
      tl.from(r.querySelector('.t'), { opacity: 0, x: -30, duration: 0.4, ease: 'expo.out' }, 0.6 + i * 0.5);
      tl.from(r.querySelector('.sp-mk'), { opacity: 0, scale: 1.8, duration: 0.4, ease: 'back.out(2)' }, 0.9 + i * 0.5);
    });
    tl.to(el, { opacity: 0, duration: 0.5 }, c.dur - 0.5);
    return { el, tl };
  },

  // Revisore del criterio prima della prova, verifica indipendente dopo.
  revisori(c, { $, gsap, node, svgEl, wire, drawIn, flow }) {
    const el = $('div', 'scene');
    $('div', 'heading', el, 'Due revisori, <span class="acc">nessuno dei due è chi ha fatto la prova</span>');
    const svg = svgEl(el);
    const n1 = node(el, 110, 300, 300, '<span class="ico">📐</span>Criterio<small>punti e soglie, scritti prima</small>');
    const n2 = node(el, 810, 300, 300, '<span class="ico">⚗</span>Prova<small>sul percorso del prodotto</small>', 'hot');
    const n3 = node(el, 1510, 300, 300, '<span class="ico">⚖</span>Verdetto<small>con la sua portata</small>');
    const r1 = pos($('div', 'sp-rev', el, '<b>Revisore del criterio</b><br>«che cosa lo farebbe passare a torto?»'), 330, 560);
    const r2 = pos($('div', 'sp-rev', el, '<b>Verifica indipendente</b><br>rilegge criterio, codice e output, senza conoscere il verdetto'), 1030, 560);
    const w1 = wire(svg, 'M410 380 L 810 380'), w2 = wire(svg, 'M1110 380 L 1510 380');
    const w3 = wire(svg, 'M560 560 L 560 400', { dash: '6 8', color: '#8b5cf6' }), w4 = wire(svg, 'M1260 560 L 1260 400', { dash: '6 8', color: '#8b5cf6' });
    const items = [[25, '', 'revisioni del criterio'], [150, '>', 'difetti bloccanti corretti prima'], [45, '', 'verifiche indipendenti'], [0, '', 'senza rilievi']];
    const ctrs = items.map(([v, pre, l], i) => pos($('div', 'sp-stat', el, '<div class="n" data-pre="' + pre + '">0</div><div class="l">' + l + '</div>'), 150 + i * 430, 790, { width: '400px' }));
    const fn = pos($('div', 'sp-foot', el, 'Kamelia, primi 18 giorni (rapporto del 14/12)'), 150, 1000);
    const tl = gsap.timeline({ paused: true });
    tl.from(el.querySelector('.heading'), { y: -30, opacity: 0, duration: 0.8, ease: 'expo.out' }, 0);
    tl.from(n1, { scale: 0.6, opacity: 0, duration: 0.5, ease: 'back.out(2)' }, 0.4);
    drawIn(tl, w1, 0.9, 0.5);
    tl.from(n2, { scale: 0.6, opacity: 0, duration: 0.5, ease: 'back.out(2)' }, 1.3);
    drawIn(tl, w2, 1.8, 0.5);
    tl.from(n3, { scale: 0.6, opacity: 0, duration: 0.5, ease: 'back.out(2)' }, 2.2);
    tl.from(r1, { y: 40, opacity: 0, duration: 0.6, ease: 'expo.out' }, 2.8);
    drawIn(tl, w3, 3.2, 0.4);
    tl.from(ctrs.slice(0, 2), { y: 30, opacity: 0, duration: 0.5, stagger: 0.3 }, 4.2);
    tl.from(r2, { y: 40, opacity: 0, duration: 0.6, ease: 'expo.out' }, 8.6);
    drawIn(tl, w4, 9.0, 0.4);
    tl.from(ctrs.slice(2), { y: 30, opacity: 0, duration: 0.5, stagger: 0.3 }, 9.6);
    tl.from(fn, { opacity: 0, duration: 0.5 }, 5);
    tl.to(el, { opacity: 0, duration: 0.5 }, c.dur - 0.5);
    const f = flow(svg, w1, { from: 1.4, speed: 0.6, color: '#2dd4bf' });
    const g = flow(svg, w2, { from: 2.3, speed: 0.6, color: '#2dd4bf' });
    const starts = [4.2, 4.5, 9.6, 9.9];
    return {
      el, tl,
      update: (lt) => {
        f(lt); g(lt);
        ctrs.forEach((e, i) => {
          const k = Math.max(0, Math.min(1, (lt - starts[i]) / 1.4));
          const n = e.querySelector('.n');
          n.textContent = n.dataset.pre + Math.round(items[i][0] * (1 - Math.pow(1 - k, 3)));
        });
      },
    };
  },

  // Chi decide che cosa.
  decide(c, { $, gsap }) {
    const el = $('div', 'scene');
    $('div', 'heading', el, 'Autonomia tecnica, <span class="acc">decisioni umane</span>');
    const colA = pos($('div', 'sp-colx', el, '<div class="h">✦ L\'agente decide</div>' +
      ['librerie, versioni, formati, protocolli', 'struttura di componenti e file', 'rischio e ordine delle domande', 'verdetti dei prototipi'].map((t) => '<div class="i">' + t + '</div>').join('')), 210, 250);
    const colB = pos($('div', 'sp-colx b', el, '<div class="h">● La persona decide</div>' +
      ['scopo, principi, fuori ambito', 'condizioni di successo', 'spese e credenziali', 'rischi accettati, merge e push'].map((t) => '<div class="i">' + t + '</div>').join('')), 1010, 250);
    const st = pos($('div', 'sp-stamp', el, '84 domande alla persona · 75 decise in giornata'), 510, 820);
    const tl = gsap.timeline({ paused: true });
    tl.from(el.querySelector('.heading'), { y: -30, opacity: 0, duration: 0.8, ease: 'expo.out' }, 0);
    tl.from(colA, { x: -80, opacity: 0, duration: 0.7, ease: 'expo.out' }, 0.3);
    tl.from(colA.querySelectorAll('.i'), { x: -20, opacity: 0, duration: 0.3, stagger: 0.15 }, 0.8);
    tl.from(colB, { x: 80, opacity: 0, duration: 0.7, ease: 'expo.out' }, 2.6);
    tl.from(colB.querySelectorAll('.i'), { x: 20, opacity: 0, duration: 0.3, stagger: 0.15 }, 3.1);
    tl.from(st, { scale: 1.5, opacity: 0, duration: 0.5, ease: 'back.out(2)' }, 5.4);
    tl.to(el, { opacity: 0, duration: 0.5 }, c.dur - 0.5);
    return { el, tl };
  },

  // I traguardi di Kamelia e il passaggio a OpenSpec.
  traguardi(c, { $, gsap, svgEl, wire, drawIn }) {
    const el = $('div', 'scene');
    $('div', 'heading', el, 'Un traguardo dichiarato, <span class="acc">poi il codice</span>');
    const svg = svgEl(el);
    const line = wire(svg, 'M140 560 L 1780 560', { color: 'rgba(255,255,255,.35)', width: 3 });
    const tappe = [
      ['27/11', 'LCO', 'scopo, principi, condizioni di successo'],
      ['28/11', 'LCA', 'specifica pronta: piano delle change, via al codice'],
      ['06/12', 'IOC', 'prodotto sul banco, condizioni misurate'],
      ['12/12', 'LCO fase 2', 'incremento: agenti aziendali'],
      ['13/12', 'LCA fase 2', 'stessi cinque criteri'],
      ['17/12', 'oggi', '87 change archiviate con OpenSpec'],
    ];
    const xs = [170, 470, 800, 1130, 1420, 1700];
    const els = tappe.map(([d, h, s], i) => {
      const dot = pos($('div', 'sp-dotm', el), xs[i] - 14, 546);
      const lab = pos($('div', 'sp-tappa' + (i % 2 ? ' down' : ''), el, '<div class="d">' + d + '</div><div class="h">' + h + '</div><div class="s">' + s + '</div>'), xs[i] - 130, i % 2 ? 600 : 330);
      return [dot, lab];
    });
    const os = pos($('div', 'sp-os', el, '<b>Spirale</b> decide l\'architettura &nbsp;→&nbsp; <b>OpenSpec</b>: change → specifiche → codice → test'), 260, 870);
    const tl = gsap.timeline({ paused: true });
    tl.from(el.querySelector('.heading'), { y: -30, opacity: 0, duration: 0.8, ease: 'expo.out' }, 0);
    drawIn(tl, line, 0.4, 4.2);
    els.forEach(([dot, lab], i) => {
      tl.from(dot, { scale: 0, duration: 0.35, ease: 'back.out(3)' }, 0.5 + i * 0.75);
      tl.from(lab, { y: i % 2 ? 30 : -30, opacity: 0, duration: 0.5, ease: 'expo.out' }, 0.6 + i * 0.75);
    });
    tl.from(os, { y: 30, opacity: 0, duration: 0.6, ease: 'expo.out' }, 5.2);
    tl.to(el, { opacity: 0, duration: 0.5 }, c.dur - 0.5);
    return { el, tl };
  },

  // Il metodo impara dai progetti: le versioni della skill e le lezioni di Kamelia.
  impara(c, { $, gsap }) {
    const el = $('div', 'scene');
    $('div', 'heading', el, 'Il metodo <span class="acc">impara dai suoi progetti</span>');
    const big = pos($('div', 'sp-bigq', el, '<div class="n">15 <span>su</span> 20</div><div class="l">difetti trovati tardi avevano una causa nel banco di prova:<br>giusto alla lettera, ma non era il prodotto</div>'), 200, 230);
    const vers = [
      ['1.2', 'criterio in punti, calibrazione separata dalla validazione'],
      ['1.4', 'revisione del criterio prima della prova'],
      ['1.8', 'prova d\'uso con una persona vera, due modi'],
      ['1.11', 'banco sul percorso del prodotto e alla sua scala'],
      ['1.14', 'limite di passi imposto dall\'harness'],
    ];
    const ve = vers.map(([v, t], i) => pos($('div', 'sp-ver' + (i === 3 ? ' hot' : ''), el, '<div class="v">' + v + '</div><div class="t">' + t + '</div>'), 200 + i * 310, 640));
    const tl = gsap.timeline({ paused: true });
    tl.from(el.querySelector('.heading'), { y: -30, opacity: 0, duration: 0.8, ease: 'expo.out' }, 0);
    tl.from(big, { scale: 0.85, opacity: 0, duration: 0.7, ease: 'expo.out' }, 0.5);
    ve.forEach((e, i) => tl.from(e, { y: 40, opacity: 0, duration: 0.5, ease: 'expo.out' }, 4.0 + i * 0.45));
    tl.to(ve[3], { scale: 1.07, duration: 0.4, ease: 'back.out(2)' }, 7.0);
    tl.to(el, { opacity: 0, duration: 0.5 }, c.dur - 0.5);
    return { el, tl };
  },
};

export const css = String.raw`
.sp-tile, .sp-ver, .sp-step, .sp-chip, .sp-card, .sp-colx, .sp-rev, .sp-os, .sp-stamp, .sp-doc { box-sizing: border-box; }
.sp-doc { position: absolute; background: rgba(13,18,30,.86); border: 1px solid rgba(255,255,255,.12); border-radius: 22px; padding: 26px 34px 30px; box-shadow: 0 30px 80px rgba(0,0,0,.45); font-family: var(--font-text); }
.sp-doc-h { display: flex; justify-content: space-between; font: 600 22px ui-monospace, 'JetBrains Mono', monospace; color: #9fb3c8; border-bottom: 1px solid rgba(255,255,255,.08); padding-bottom: 16px; margin-bottom: 10px; }
.sp-dim { color: #64748b; font-weight: 400; }
.sp-row { position: relative; display: flex; align-items: center; gap: 22px; padding: 20px 0; font-size: 36px; color: var(--ink); border-bottom: 1px dashed rgba(255,255,255,.06); }
.sp-row .t { flex: 1; }
.sp-mk { font: 600 22px ui-monospace, 'JetBrains Mono', monospace; padding: 6px 14px; border-radius: 10px; white-space: nowrap; }
.sp-mk.amb { color: #fbbf24; background: rgba(245,158,11,.14); border: 1px solid rgba(245,158,11,.5); }
.sp-mk.ok { color: #5eead4; background: rgba(45,212,191,.12); border: 1px solid rgba(45,212,191,.5); }
.sp-mk.vio { color: #c4b5fd; background: rgba(139,92,246,.14); border: 1px solid rgba(139,92,246,.5); }
.sp-x { position: absolute; right: 250px; font: 800 30px var(--font-display); color: #f87171; border: 3px solid #f87171; border-radius: 10px; padding: 2px 14px; transform: rotate(-6deg); background: rgba(40,10,14,.85); }
.sp-step { position: absolute; width: 300px; padding: 16px 20px; border-radius: 18px; background: rgba(13,18,30,.9); border: 2px solid rgba(255,255,255,.14); text-align: center; }
.sp-step .h { font: 700 30px var(--font-display); color: var(--ink); }
.sp-step .s { font-size: 21px; color: #a8b6c8; margin-top: 6px; line-height: 1.35; }
.sp-step b { color: var(--accent); font-family: ui-monospace, monospace; }
.sp-ctr { position: absolute; width: 240px; text-align: center; }
.sp-ctr .n { font: 800 84px var(--font-display); color: var(--ink); line-height: 1; text-shadow: 0 0 40px rgba(45,212,191,.5); }
.sp-ctr .l { font-size: 22px; color: #94a3b8; letter-spacing: .12em; text-transform: uppercase; }
.sp-case { position: absolute; display: flex; gap: 40px; align-items: center; }
.sp-case svg { width: 180px; height: 180px; }
.sp-case .k { font: 700 22px var(--font-text); letter-spacing: .3em; color: var(--accent); }
.sp-case .t { font: 800 110px var(--font-display); color: var(--ink); line-height: 1; }
.sp-case .s { font-size: 34px; color: #cbd5e1; }
.sp-chip { position: absolute; width: 260px; text-align: center; padding: 16px 0; border-radius: 14px; font: 600 28px ui-monospace, 'JetBrains Mono', monospace; color: #e2e8f0; background: rgba(255,255,255,.06); border: 1px solid rgba(255,255,255,.14); }
.sp-stat { position: absolute; width: 260px; }
.sp-stat .n { font: 800 76px var(--font-display); color: var(--ink); line-height: 1.05; background: linear-gradient(90deg, var(--accent), var(--accent3)); -webkit-background-clip: text; background-clip: text; color: transparent; }
.sp-stat .l { font-size: 25px; color: #a8b6c8; }
.sp-grid { position: absolute; display: grid; grid-template-columns: repeat(11, 114px); gap: 10px; }
.sp-tile { height: 84px; border-radius: 10px; background: color-mix(in srgb, var(--c) 22%, #0d121e); border: 2px solid var(--c); padding: 6px 8px; overflow: hidden; }
.sp-tile .n { font: 700 19px ui-monospace, monospace; color: var(--c); }
.sp-tile .s { font-size: 13px; color: #cbd5e1; line-height: 1.15; margin-top: 3px; }
.sp-side { position: absolute; width: 380px; }
.sp-bignum .n { font: 800 150px var(--font-display); line-height: 1; color: var(--ink); }
.sp-bignum .l { font-size: 28px; color: #94a3b8; letter-spacing: .1em; text-transform: uppercase; margin-bottom: 26px; }
.sp-leg { display: flex; align-items: center; gap: 18px; font-size: 32px; color: var(--ink); padding: 8px 0; }
.sp-leg .dot { width: 26px; height: 26px; border-radius: 7px; }
.sp-leg .v { font: 800 46px var(--font-display); width: 74px; text-align: right; }
.sp-leg .l { color: #cbd5e1; }
.sp-note { margin-top: 34px; font-size: 30px; line-height: 1.35; color: #fecaca; }
.sp-list { position: absolute; width: 640px; overflow: hidden; border-radius: 20px; background: rgba(13,18,30,.75); border: 1px solid rgba(255,255,255,.1); -webkit-mask-image: linear-gradient(transparent, #000 12%, #000 88%, transparent); mask-image: linear-gradient(transparent, #000 12%, #000 88%, transparent); }
.sp-li { display: flex; gap: 16px; align-items: center; height: 48px; padding: 0 22px; font: 500 21px ui-monospace, 'JetBrains Mono', monospace; color: #cbd5e1; white-space: nowrap; }
.sp-li .n { color: #64748b; width: 66px; }
.sp-li .s { flex: 1; overflow: hidden; text-overflow: ellipsis; }
.sp-li .v { font-size: 17px; }
.sp-card { position: absolute; width: 1000px; padding: 40px 48px; border-radius: 26px; background: rgba(13,18,30,.92); border: 1px solid rgba(255,255,255,.16); box-shadow: 0 40px 100px rgba(0,0,0,.5); }
.sp-card .top { display: flex; gap: 20px; align-items: center; }
.sp-card .top .n { font: 700 34px ui-monospace, monospace; color: #94a3b8; }
.sp-card .top .v { font: 700 22px var(--font-text); color: #0b0f17; padding: 6px 16px; border-radius: 999px; text-transform: uppercase; letter-spacing: .08em; }
.sp-card .t { font: 700 50px var(--font-display); color: var(--ink); margin-top: 18px; }
.sp-card .big { font: 800 200px var(--font-display); line-height: 1; margin-top: 18px; }
.sp-card .bl { font-size: 34px; color: #e2e8f0; }
.sp-card .s { font-size: 27px; color: #a8b6c8; margin-top: 24px; line-height: 1.4; }
.sp-rev { position: absolute; width: 460px; padding: 18px 24px; border-radius: 16px; border: 1px dashed rgba(139,92,246,.7); background: rgba(30,20,60,.6); font-size: 24px; color: #ddd6fe; line-height: 1.4; }
.sp-rev b { color: #fff; font-size: 27px; }
.sp-foot { position: absolute; font-size: 20px; color: #64748b; }
.sp-colx { position: absolute; width: 700px; padding: 30px 40px; border-radius: 22px; background: rgba(13,18,30,.85); border: 2px solid rgba(45,212,191,.5); }
.sp-colx.b { border-color: rgba(139,92,246,.6); }
.sp-colx .h { font: 800 42px var(--font-display); color: var(--ink); margin-bottom: 18px; }
.sp-colx .i { font-size: 31px; color: #cbd5e1; padding: 10px 0; border-top: 1px solid rgba(255,255,255,.07); }
.sp-stamp { position: absolute; width: 900px; text-align: center; font: 700 34px var(--font-display); color: var(--accent); border: 2px solid var(--accent); border-radius: 14px; padding: 14px 0; background: rgba(45,212,191,.08); }
.sp-dotm { position: absolute; width: 28px; height: 28px; border-radius: 50%; background: var(--accent); box-shadow: 0 0 24px rgba(45,212,191,.8); }
.sp-tappa { position: absolute; width: 260px; text-align: center; }
.sp-tappa .d { font: 600 22px ui-monospace, monospace; color: #94a3b8; }
.sp-tappa .h { font: 800 42px var(--font-display); color: var(--ink); }
.sp-tappa .s { font-size: 21px; color: #a8b6c8; line-height: 1.3; }
.sp-os { position: absolute; width: 1400px; text-align: center; font-size: 32px; color: #e2e8f0; padding: 20px; border-radius: 16px; background: rgba(139,92,246,.12); border: 1px solid rgba(139,92,246,.5); }
.sp-os b { color: #fff; }
.sp-bigq { position: absolute; width: 1520px; }
.sp-bigq .n { font: 800 170px var(--font-display); line-height: 1; color: #f87171; }
.sp-bigq .n span { font-size: 80px; color: #94a3b8; }
.sp-bigq .l { font-size: 38px; color: #e2e8f0; line-height: 1.35; margin-top: 12px; }
.sp-ver { position: absolute; width: 290px; padding: 18px 20px; border-radius: 16px; background: rgba(13,18,30,.88); border: 1px solid rgba(255,255,255,.14); }
.sp-ver.hot { border: 2px solid var(--accent); box-shadow: 0 0 40px rgba(45,212,191,.35); }
.sp-ver .v { font: 800 44px var(--font-display); color: var(--accent); }
.sp-ver .t { font-size: 22px; color: #cbd5e1; line-height: 1.35; margin-top: 6px; }
`;
