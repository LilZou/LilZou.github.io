"""Baut aus website-quelle/ die fertigen Seiten in docs/ (von dort veroeffentlicht GitHub Pages).
Gestaltung, Schrift und Tab-Symbol stecken danach in jeder HTML-Datei,
damit sie auch einzeln (z. B. per Doppelklick) richtig angezeigt wird.
Aufruf: python3 bauen.py"""
import base64, shutil
from pathlib import Path
Q = Path(__file__).resolve().parent
Z = Q.parent / 'docs'
def daten(datei, typ):
    return f'data:{typ};base64,' + base64.b64encode((Q / datei).read_bytes()).decode()
css = (Q / 'stil.css').read_text().replace('schrift/comfortaa-bold.woff2', daten('schrift/comfortaa-bold.woff2', 'font/woff2'))
Z.mkdir(exist_ok=True)
for seite in Q.glob('*.html'):
    t = seite.read_text()
    for alt, neu in (('<link rel="stylesheet" href="stil.css">', f'<style>\n{css}</style>'),
                     ('href="favicon.svg"', f'href="{daten("favicon.svg", "image/svg+xml")}"')):
        assert t.count(alt) == 1, (seite.name, alt)
        t = t.replace(alt, neu)
    t = t.replace('<script src="zurueck.js"></script>', f'<script>\n{(Q / "zurueck.js").read_text()}</script>')
    (Z / seite.name).write_text(t)
shutil.copy(Q / 'schrift/Comfortaa-Lizenz.txt', Z / 'Comfortaa-Lizenz.txt')
