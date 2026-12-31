// Zeichnet die Beispielbilder der Anleitung mit der echten Anwendung. Aufruf: node website-quelle/bilder/dastrudraw.mjs
import { readFileSync, writeFileSync } from 'node:fs'; import { browser } from './browser.mjs';
const hier = n => new URL(n, import.meta.url), B = await browser();
const bilder = {
  'liste-einfuegen': `VORLAGEN.liste({ werte: ['Anna', 'Ben', 'Cem'], namen: true, op: 'ein', neu: 'Bea', pos: 2 }, mass)`,
  'liste-loeschen': `VORLAGEN.liste({ werte: ['Anna', 'Ben', 'Cem'], namen: true, op: 'aus', pos: 2 }, mass)`,
  graph: `VORLAGEN.graph({ werte: ['A', 'B', 'C', 'D', 'E'], kanten: 'A-B 3, B-C 2, B->D 1, C-E 4, D-E 1' }, mass)`,
  baum: `VORLAGEN.baum({ werte: ['8', '3', '10', '1', '6', '14'], sortiert: true, namen: true }, mass)`,
  push: `VORLAGEN.stapel({ werte: ['A', 'B', 'C'], namen: true, op: 'ein', neu: 'D' }, mass)`,
  dequeue: `VORLAGEN.schlange({ werte: ['A', 'B', 'C'], namen: true, op: 'aus' }, mass)`,
  frei: `(() => { const f = (id, art, x, y, b, h, text = '', m = {}) => ({ id, art, x, y, b, h, text, gr: 16, linie: SCHWARZ, fuell: '#ffffff', strich: false, in: null, ...m }), l = (id, a, b, m = {}) => ({ id, von: { f: a }, nach: { f: b }, knicke: [], spitze: 'e', punkt: true, strich: false, linie: SCHWARZ, text: '', gr: 16, ...m });
    return { formen: [f('a', 'r', 0, 0, 180, 60), f('a1', 'r', 0, 0, 110, 60, 'Anna', { in: 'a', fuell: '#dcebfa' }), f('a2', 'r', 110, 0, 70, 60, '', { in: 'a' }), f('b', 'r', 260, 110, 180, 60), f('b1', 'r', 260, 110, 110, 60, 'Ben', { in: 'b', fuell: '#dcebfa' }), f('b2', 'r', 370, 110, 70, 60, '', { in: 'b' }), f('k', 'k', 20, 112, 56, 56, 'x')],
      linien: [l('1', 'a2', 'b', { knicke: [{ x: 350, y: 30 }], nr: 1 }), l('2', 'k', 'b', { punkt: false, kreuz: true })] }; })()` };
await B.groesse(800, 560, false, 2); await B.lade(readFileSync(hier('../../../dastrudraw/DaStruDraw.html'), 'utf8'));
for (const [n, t] of Object.entries(bilder)) {
  const svg = await B.js(`(() => { const Q = ${t}, g = grenzen(Q, mass), z = w => Math.round(w * 10) / 10; return '<svg viewBox="' + [g.x, g.y, g.b, g.h].map(z).join(' ') + '" width="' + Math.ceil(g.b) + '">' + inhalt(Q, mass) + '</svg>'; })()`);
  if (/NaN|undefined/.test(svg)) throw new Error(n); writeFileSync(hier(`dastrudraw-${n}.svg`), svg); console.log(n, svg.length);
}
await B.js(`VS.art = 'liste'; $('vorlage').click(); document.activeElement.blur()`); await new Promise(r => setTimeout(r, 300));
const k = await B.js(`(({ x, y, width, height }) => ({ x, y, width, height, scale: 1 }))($('vorlagen').getBoundingClientRect())`), foto = Buffer.from((await B.s('Page.captureScreenshot', { format: 'webp', quality: 82, clip: k })).data, 'base64'); writeFileSync(hier('dastrudraw-vorlagen.webp'), foto); console.log('Foto', foto.length, B.fehler); await B.zu();
