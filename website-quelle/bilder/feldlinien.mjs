// Bilder der Anleitung zu „Feldlinien zeichnen“. Aufruf: node website-quelle/bilder/feldlinien.mjs
import { readFileSync, writeFileSync } from 'node:fs'; import { browser } from './browser.mjs';
const hier = n => new URL(n, import.meta.url), B = await browser(), leg = async (n, b) => { writeFileSync(hier(`feldlinien-${n}.webp`), b); console.log(n, b.length); };
await B.groesse(1120, 720, false, 1.5); await B.lade(readFileSync(hier('../../../feldlinien-zeichnen/feldlinien.html'), 'utf8'));
await B.js(`wahl = new Set([Z.koerper[0].id]); neuGewaehlt(); 0`); await leg('fenster', await B.foto('webp', false, 82));
const bild = async (n, name, mehr = '') => { await B.js(`laden(${JSON.stringify(name)}); Object.assign(Z, { B: 12, H: 7, pot: false, sw: false }); ${mehr}; oberflaeche(); zeichnen(); 0`); await new Promise(r => setTimeout(r, 400));
  const d = await B.js(`(async () => { const i = new Image(); i.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svgText()); await i.decode(); const c = document.createElement('canvas'); c.width = 960; c.height = 960 * Z.H / Z.B; const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, 960, c.height); x.drawImage(i, 0, 0, 960, c.height); return c.toDataURL('image/webp', .85).split(',')[1]; })()`); await leg(n, Buffer.from(d, 'base64')); };
await bild('dipol', 'Plus und Minus', 'Z.pot = true');
await bild('probe', 'Plus und Minus', 'Z.probe.an = true; Z.probe.x = -.5; Z.probe.y = 1.75; Z.maszstab = 2');
await bild('ungleich', 'Plus und Minus', 'Z.koerper[0].q = 3');
await bild('kondensator', 'Plattenkondensator');
await bild('hufeisen', 'Hufeisenmagnet');
await bild('helmholtz', 'Helmholtzspulen', 'Z.H = 8');
await bild('abstossung', 'Zwei Magnete, Abstoßung', 'Z.B = 14; Z.H = 7');
await bild('sw', 'Stabmagnet', 'Z.sw = true');
console.log('Fehler', B.fehler); await B.zu();
