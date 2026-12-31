// Bilder der Anleitung zu MaTeeMaTisch. Aufruf: node website-quelle/bilder/mateematisch.mjs
import { readFileSync, writeFileSync } from 'node:fs'; import { browser } from './browser.mjs';
const hier = n => new URL(n, import.meta.url), B = await browser(), leg = async (n, b) => { writeFileSync(hier(`mateematisch-${n}.webp`), b); console.log(n, b.length); };
await B.groesse(1000, 720, false, 1.5); await B.lade(readFileSync(hier('../../../funktionsdatenbank/mateematisch/mateematisch.html'), 'utf8'));
/* eine Aufgabe suchen, die gut als Beispiel taugt */
const suche = (w, muster) => B.js(`(() => { wahl = { ...wahl, ...${JSON.stringify(w)} }; zeigeWahl(); stand.geloest = 6; for (let i = 0; i < 6000; i++) { const a = neueAufgabe(wahl); if (${muster}.test(a.f)) { erste = a; stelle(a); return [a.f, a.loesung, ...(a.fehler ?? []).map(f => f.join(' => '))]; } } throw new Error('keine passende Aufgabe'); })()`);
const tippe = t => B.js(`$('eingabe').value = ${JSON.stringify(t)}; vorschau(); 0`);
console.log(await suche({ modus: 'ab', arten: ['ganz'], regeln: [], stufe: 1, erhoeht: false }, '/^\\dx\\^\\(3\\)[+-]\\d?x\\^\\(2\\)[+-]\\d$/')); await B.js(`$('eingabe').value = aufgabe.loesung.split(/(?<!^)[+-]/)[0].replace(/[()]/g, ''); vorschau(); 0`); await leg('fenster', await B.foto('webp', false, 82));
await B.js(`$('eingabe').value = aufgabe.loesung; vorschau(); stand.geloest = 9; pruefen(); 0`); await leg('tasse', await B.teil('header > div:first-child, header > svg, #brett > :not(#tasten):not([hidden])', 8));
const k = await suche({ modus: 'ab', arten: ['exp'], regeln: ['k'], stufe: 1, erhoeht: false }, '/^\\d?e\\^\\((-?\\dx)\\)$/'); console.log(k);
await tippe(k[2].split(' => ')[0]); await B.js(`pruefen(); 0`); await leg('fehler', await B.teil('#aufgabe, #blatt, #meldung', 8));
await B.js(`tipp(); tipp(); tipp(); zeigen(); 0`); await leg('hilfe', await B.teil('#hilfen', 8));
await B.js(`$('teilen').click(); document.activeElement.blur(); 0`); await leg('teilen', await B.teil('#qr'));
await B.js(`$('zu').click(); 0`); console.log(await suche({ modus: 'auf', arten: ['ganz'], regeln: [], stufe: 1 }, '/^\\dx\\^\\(2\\)[+-]\\d$/')); await B.js(`$('eingabe').value = aufgabe.loesung + '+c'; vorschau(); pruefen(); 0`); await leg('aufleiten', await B.teil('#aufgabe, #blatt, #meldung', 8));
console.log('Fehler', B.fehler); await B.zu();
