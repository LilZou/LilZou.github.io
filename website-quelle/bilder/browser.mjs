// Startet Brave unsichtbar und liefert Funktionen zum Laden, Ausführen und Fotografieren. Nur für bilder/*.mjs und Tests.
import { spawn } from "node:child_process";
export async function browser(port = 9400 + Math.floor(Math.random() * 400)) {
  const p = spawn('timeout', ['80', 'flatpak', 'run', 'com.brave.Browser', '--headless', '--user-data-dir=/tmp/brave-bilder-' + port, '--remote-debugging-port=' + port, '--no-first-run', 'about:blank'], { stdio: 'ignore' });
  let ziel; for (let i = 0; i < 80 && !ziel; i++) { await new Promise(r => setTimeout(r, 250)); try { ziel = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === 'page'); } catch {} }
  if (!ziel) { p.kill(); throw new Error('Browser startet nicht'); }
  const ws = new WebSocket(ziel.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r); let nr = 0; const offen = new Map(), fehler = [];
  ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id) { offen.get(d.id)(d); offen.delete(d.id); } if (d.method === 'Runtime.exceptionThrown') fehler.push(d.params.exceptionDetails.exception?.description ?? d.params.exceptionDetails.text); };
  const s = (method, params = {}) => new Promise((ja, nein) => { const id = ++nr; offen.set(id, d => d.error ? nein(new Error(method + ': ' + d.error.message)) : ja(d.result)); ws.send(JSON.stringify({ id, method, params })); });
  await s('Page.enable'); await s('Emulation.setScrollbarsHidden', { hidden: true }); await s('Runtime.enable');
  const js = async t => { const r = await s('Runtime.evaluate', { expression: t, returnByValue: true, awaitPromise: true }); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description); return r.result.value; };
  return { s, js, fehler,
    groesse: (width, height, mobile = false, deviceScaleFactor = 1) => s('Emulation.setDeviceMetricsOverride', { width, height, mobile, deviceScaleFactor }),
    async lade(html) { await s('Page.navigate', { url: 'about:blank' }); await new Promise(r => setTimeout(r, 200)); const { frameTree } = await s('Page.getFrameTree'); await s('Page.setDocumentContent', { frameId: frameTree.frame.id, html }); await js('document.fonts.ready.then(() => new Promise(r => setTimeout(r, 250)))'); },
    async foto(format = 'png', ganz = false, quality) { return Buffer.from((await s('Page.captureScreenshot', { format, captureBeyondViewport: ganz, ...(quality ? { quality } : {}), ...(ganz ? { clip: { x: 0, y: 0, scale: 1, ...await js('({ width: innerWidth, height: document.documentElement.scrollHeight })') } } : {}) })).data, 'base64'); },
    /* Ausschnitt, der alle gefundenen Elemente umfasst, als WebP */
    async teil(auswahl, rand = 0) { await new Promise(r => setTimeout(r, 250)); await js('scrollTo(0, 0)'); const clip = await js(`(() => { const l = [...document.querySelectorAll(${JSON.stringify(auswahl)})].filter(e => e.offsetWidth || e.getBoundingClientRect().width).map(e => e.getBoundingClientRect()), x = Math.min(...l.map(r => r.left)) + scrollX - ${rand}, y = Math.min(...l.map(r => r.top)) + scrollY - ${rand}; return { x, y, width: Math.max(...l.map(r => r.right)) + scrollX + ${rand} - x, height: Math.max(...l.map(r => r.bottom)) + scrollY + ${rand} - y, scale: 1 }; })()`); return Buffer.from((await s('Page.captureScreenshot', { format: 'webp', quality: 82, captureBeyondViewport: true, clip })).data, 'base64'); },
    async zu() { try { await s('Browser.close'); } catch {} p.kill(); } };
}
