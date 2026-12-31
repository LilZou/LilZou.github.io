// Bilder der Anleitung zu „QR-Code erstellen“, WLAN erfunden, IBAN ist das übliche Musterbeispiel. Aufruf: node website-quelle/bilder/qr-code.mjs
import { readFileSync, writeFileSync } from 'node:fs'; import { browser } from './browser.mjs';
const hier = n => new URL(n, import.meta.url), B = await browser(), leg = async (n, b) => { writeFileSync(hier(`qr-code-${n}.webp`), b); console.log(n, b.length); };
await B.groesse(960, 760, false, 1.5); await B.lade(readFileSync(hier('../../../qr-code/qr-code.html'), 'utf8'));
const fuelle = o => B.js(`(async () => { for (const [k, v] of Object.entries(${JSON.stringify(o)})) $(k).value = v; await aktualisiere(); await $('bild').decode().catch(() => {}); })()`);
const zeige = a => B.js(`art = ${JSON.stringify(a)}; zeigeArten(); 0`);
await fuelle({ url: 'https://maphinf.de', unter: 'Programme für Mathe, Physik und Informatik' }); await leg('fenster', await B.foto('webp', false, 82));
await zeige('wlan'); await fuelle({ netz: 'Gast-WLAN', pw: 'Muffin-Pause-7', unter: 'Gäste-WLAN' }); await leg('wlan', await B.teil('#bild'));
await zeige('geld'); await fuelle({ name: 'Klassenkasse 9b', iban: 'DE89 3704 0044 0532 0130 00', betrag: '12,50', zweck: 'Museum, Nachname', unter: '' }); await leg('geld', await B.teil('[data-art=geld]', 10));
const icon = readFileSync(hier('../favicon.svg')).toString('base64');
await zeige('link'); await B.js(`(async () => { const i = await ladeBild('data:image/svg+xml;base64,${icon}'), c = document.createElement('canvas'); c.width = c.height = 480; const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, 480, 480); x.drawImage(i, 0, 0, 480, 480); eigenes = c.toDataURL(); logo = 'eigenes'; zeigeLogos(); })()`);
await fuelle({ url: 'https://maphinf.de', unter: 'maphinf.de' }); await leg('bild', await B.teil('#bild'));
console.log('Fehler', B.fehler); await B.zu();
