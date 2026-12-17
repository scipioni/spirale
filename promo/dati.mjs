// Legge i prototipi di Kamelia e scrive prototipi.json per le scene (node dati.mjs [cartella kamelia]).
import fs from 'node:fs';
import path from 'node:path';
const K = process.argv[2] ?? '/lab/kamelia';
const dir = path.join(K, 'prototipi');
const out = [];
for (const d of fs.readdirSync(dir).filter((x) => /^\d{3}-/.test(x)).sort()) {
  const f = path.join(dir, d, 'ESITO.md');
  const txt = fs.existsSync(f) ? fs.readFileSync(f, 'utf8') : '';
  const titolo = (txt.match(/^#\s+(.+)$/m) || [, d])[1].trim();
  let esito = 'inventario';
  const i = txt.search(/^#+\s*Verdetto/im);
  if (i >= 0) {
    const m = txt.slice(i, i + 1500).match(/confermat|parzial|smentit|inconcludent/i);
    if (m) esito = { confermat: 'confermata', parzial: 'parziale', smentit: 'smentita', inconcludent: 'inconcludente' }[m[0].toLowerCase()];
  }
  out.push({ n: d.slice(0, 3), slug: d.slice(4), titolo, esito });
}
fs.writeFileSync(new URL('prototipi.json', import.meta.url), JSON.stringify(out, null, 1) + '\n');
fs.writeFileSync(new URL('prototipi.js', import.meta.url), '// Generato da dati.mjs: non modificare a mano.\nexport const prototipi = ' + JSON.stringify(out) + ';\n');
const conta = out.reduce((a, p) => ((a[p.esito] = (a[p.esito] || 0) + 1), a), {});
console.log(out.length, conta);
