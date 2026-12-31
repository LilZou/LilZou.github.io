// Bilder der Anleitung zu „Sitzplätze losen“, alle Namen erfunden. Aufruf: node website-quelle/bilder/sitzplaetze.mjs
import { readFileSync, writeFileSync } from 'node:fs'; import { browser } from './browser.mjs';
const hier = n => new URL(n, import.meta.url), B = await browser(), leg = async (n, b) => { writeFileSync(hier(`sitzplaetze-${n}.webp`), b); console.log(n, b.length); };
await B.groesse(860, 760, false, 1.5); await B.lade(readFileSync(hier('../../../sitzplaetze-losen/sitzplaetze.html'), 'utf8'));
await B.js(`(() => { let s = 7; Math.random = () => (s = s * 16807 % 2147483647) / 2147483647;
  const namen = 'Ada Birnbaum,Ben Kirsch,Cleo Pflaume,Dario Quitte,Emil Mandel,Finja Walnuss,Greta Hasel,Hugo Dattel,Ida Feige,Jonte Melone,Kira Holunder,Linus Rosine,Mila Zimt,Nils Vanille,Orla Ingwer,Paul Kakao,Romy Nougat,Silas Krokant,Tilda Streusel,Umut Glasur,Vera Waffel,Wim Butter,Yara Zucker,Zoe Muffin'.split(',').map(leseName);
  const k = { id: 'k', name: '9b', schueler: [], regeln: [], plaene: [], entwurf: null, raum: D.raeume[0].id }; D.klassen = [k]; D.klasse = 'k'; namenDazu(k, namen); k.schueler[3].brille = k.schueler[8].brille = true;
  k.regeln.push({ typ: 'nie', a: k.schueler[1].id, b: k.schueler[4].id }); A.losen(); A.allesZeigen(); A.uebernehmen(); tab = 'plan'; zeichne(); })()`);
await leg('plan', await B.teil('.raum'));
// Ziehen mit der Maus, mittendrin fotografiert
const [a, z] = await B.js(`[...document.querySelectorAll('.platz[data-w]:not(.frei)')].filter((_, i) => i === 1 || i === 14).map(e => { const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; })`);
const maus = (type, x, y) => B.s('Input.dispatchMouseEvent', { type, x, y, button: 'left', buttons: 1, clickCount: 1 });
await maus('mousePressed', ...a); await maus('mouseMoved', a[0] + 20, a[1] + 20); await maus('mouseMoved', z[0] - 22, z[1] - 14); await leg('ziehen', await B.teil('.raum')); await maus('mouseReleased', ...z);
await B.js(`A.losen(); speichere(); zeichne(); K().entwurf.offen = 9; oeffneBuehne(); B.laeuft = true; zeichneBuehne('Cleo'); 0`); await leg('aufdecken', await B.foto('webp', false, 82));
await B.js(`schliesseBuehne(); A.allesZeigen(); A.uebernehmen(); tab = 'klasse'; mehrOffen = true; zeichne(); 0`); await leg('klasse', await B.teil('.spalten > div:first-child > .kasten'));
await B.js(`(() => { const r = D.raeume[0]; for (const i of [27, 35]) r.plaetze[i] = false; tab = 'raum'; zeichne(); })()`); await maus('mouseMoved', 5, 5); await leg('raum', await B.teil('#inhalt .kasten'));
const w = await B.js(`(async () => { tab = 'plan'; D.raeume[0].plaetze = D.raeume[0].plaetze.map(() => true); zeichne(); const f = wordDatei(), b = new Uint8Array(await f.arrayBuffer()); let t = ''; for (const x of b) t += String.fromCharCode(x); return btoa(t); })()`);
if (process.argv[2]) writeFileSync(process.argv[2], Buffer.from(w, 'base64')); // Word-Datei, das Bild davon entsteht mit LibreOffice
console.log('Fehler', B.fehler); await B.zu();
