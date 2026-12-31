"""Baut aus website-quelle/ die fertigen Seiten in docs/ (von dort veroeffentlicht GitHub Pages).
Gestaltung, Schrift, Bilder und Tab-Symbol stecken danach in jeder HTML-Datei,
damit sie auch einzeln (z. B. per Doppelklick) richtig angezeigt wird.
Neuigkeiten stehen in neuigkeiten.json (neueste zuerst); "aufkleber": true zeigt sie vier Wochen lang auf der Startseite.
Aufruf: python3 bauen.py"""
import base64, datetime, itertools, json, re, shutil
from html import escape
from pathlib import Path
Q = Path(__file__).resolve().parent
Z = Q.parent / 'docs'
MONATE = 'Januar Februar März April Mai Juni Juli August September Oktober November Dezember'.split()
def daten(datei, typ):
    return f'data:{typ};base64,' + base64.b64encode((Q / datei).read_bytes()).decode()
def tag(iso):
    d = datetime.date.fromisoformat(iso)
    return f'{d.day}. {MONATE[d.month - 1]} {d.year}'
NEU = json.loads((Q / 'neuigkeiten.json').read_text())
assert [n['datum'] for n in NEU] == sorted((n['datum'] for n in NEU), reverse=True), 'neuigkeiten.json: neueste zuerst'
def aufkleber(m):
    n = next((n for n in NEU if n['app'] == m[1] and n.get('aufkleber')), None)
    return f'<p class="neu" data-ab="{n["datum"]}"><a href="neu.html" title="Was ist neu?">Neu</a> {escape(n["titel"])}</p>' if n else ''
def neuigkeiten(_):
    t = ''
    for datum, gruppe in itertools.groupby(NEU, lambda n: n['datum']):
        t += f'<section class="tag"><h2><time datetime="{datum}">{tag(datum)}</time></h2>\n'
        for n in gruppe:
            wohin = 'Zur Anleitung' if n['link'].startswith('anleitung') else 'Zur Startseite'
            t += f'<article class="{n["fach"]}"><p class="programm">{escape(n["name"])}</p><h3>{escape(n["titel"])}</h3><p>{escape(n["text"])} <a href="{n["link"]}">{wohin}</a></p></article>\n'
        t += '</section>\n'
    return t
def bild(m):
    datei, text = m[1], escape(m[2])
    if datei.endswith('.svg'):
        return (Q / 'bilder' / datei).read_text().replace('<svg ', f'<svg role="img" aria-label="{text}" ', 1)
    return f'<img src="{daten("bilder/" + datei, "image/webp")}" alt="{text}">'
css = (Q / 'stil.css').read_text().replace('schrift/comfortaa-bold.woff2', daten('schrift/comfortaa-bold.woff2', 'font/woff2'))
Z.mkdir(exist_ok=True)
for seite in Q.glob('*.html'):
    t = seite.read_text()
    for alt, neu in (('<link rel="stylesheet" href="stil.css">', f'<style>\n{css}</style>'),
                     ('href="favicon.svg"', f'href="{daten("favicon.svg", "image/svg+xml")}"')):
        assert t.count(alt) == 1, (seite.name, alt)
        t = t.replace(alt, neu)
    t = re.sub(r'<!--neu:([\w-]+)-->', aufkleber, t)
    t = t.replace('<!--neuigkeiten-->', neuigkeiten(None)).replace('<!--neu-datum-->', tag(NEU[0]['datum']))
    t = re.sub(r'<!--bild:(\S+) (.+?)-->', bild, t)
    assert not re.search(r'<!--(neu|bild)', t), seite.name
    t = t.replace('<script src="zurueck.js"></script>', f'<script>\n{(Q / "zurueck.js").read_text()}</script>')
    (Z / seite.name).write_text(t)
shutil.copy(Q / 'schrift/Comfortaa-Lizenz.txt', Z / 'Comfortaa-Lizenz.txt')
