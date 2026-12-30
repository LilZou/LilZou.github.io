/* Kam man aus einer der Apps, führt der Link oben dorthin zurück, sonst zur Startseite.
   Es wird nichts gespeichert: Die App steht in der Herkunft des Aufrufs oder hinter dem # in der Adresse. */
{
  const APPS = { 'mateematisch': 'MaTeeMaTisch', 'feldlinien-zeichnen': 'Feldlinien zeichnen', 'sitzplaetze-losen': 'Sitzplätze losen', 'qr-code': 'QR-Code erstellen', 'dastrudraw': 'DaStruDraw' };
  let her = null; try { her = new URL(document.referrer); } catch {}
  const direkt = her && her.origin === location.origin ? her.pathname.split('/')[1] : '', app = Object.hasOwn(APPS, direkt) ? direkt : location.hash.slice(1);
  if (Object.hasOwn(APPS, app)) {
    const a = document.querySelector('.zurueck'); a.textContent = 'Zurück zu „' + APPS[app] + '“'; a.href = '/' + app + '/';
    // direkt aus der App: im Verlauf zurück, damit sie möglichst so bleibt, wie sie war
    if (app === direkt && history.length > 1) a.onclick = e => { if (!(e.ctrlKey || e.metaKey || e.shiftKey)) { e.preventDefault(); const uhr = setTimeout(() => location.href = a.href, 800); addEventListener('pagehide', () => clearTimeout(uhr), { once: true }); history.back(); } };
    document.querySelectorAll('a[href="impressum.html"], a[href="datenschutz.html"]').forEach(l => l.href += '#' + app);
  }
}
