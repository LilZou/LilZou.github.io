"""Erzeugt youtube/maphinf-banner.svg (2560 x 1440). Braucht fonttools.
Auf dem Handy sichtbar ist nur die Mitte (1546 x 423), am Rechner der Streifen
2560 x 423, am Fernseher das ganze Bild."""
import math, runpy, sys, tempfile
from pathlib import Path
H = Path(__file__).resolve().parent
alt = sys.argv; sys.argv = ['x', tempfile.mkdtemp()]
L = runpy.run_path(str(H / 'logo_bauen.py')); sys.argv = alt
O, text, fig = L['O'], L['text'], L['fig']
GR, OR, BL = '#3c8d5a', '#e8792b', '#2f7fb8'
K = 40  # Kaestchen
def pfad(p): return 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in p)
def linie(d, f, b=9): return f'<path d="{d}" fill="none" stroke="{f}" stroke-width="{b}" stroke-linecap="round" stroke-linejoin="round"/>'
t = ['<rect width="2560" height="1440" fill="#fff"/>']
t.append(linie(''.join(f'M{x} 0V1440' for x in range(0, 2561, K)) + ''.join(f'M0 {y}H2560' for y in range(0, 1441, K)), '#dce8f2', 2))
# Mathe links: Achsen und kubische Funktion
ox, oy = 240, 720
t.append(linie(f'M40 {oy}H440 M{ox} 1200V240', O, 5))
t.append(f'<path d="M462 {oy}l-30 -13v26z M{ox} 218l-13 30h26z" fill="{O}"/>')
t.append(linie(pfad([(ox + u * 80, oy - (u**3 - 3 * u) * 80) for u in [i / 40 - 2.28 for i in range(183)]]), GR, 11))
# Physik rechts: Feldlinien eines Dipols, numerisch verfolgt
q = [(2320, 560, 1), (2320, 880, -1)]
def feld(x, y):
    ex = ey = 0
    for a, b, s in q:
        r = math.hypot(x - a, y - b) ** 3; ex += s * (x - a) / r; ey += s * (y - b) / r
    n = math.hypot(ex, ey); return ex / n, ey / n
def feldlinie(p, k):
    t.append(linie(pfad(p), OR, 7))
    x, y = p[k]; d = math.degrees(math.atan2(p[k + 1][1] - y, p[k + 1][0] - x))
    t.append(f'<path transform="translate({x:.1f} {y:.1f}) rotate({d:.1f})" d="M14 0L-12 -13V13Z" fill="{OR}"/>')
# sechs Linien zwischen den Ladungen, je zwei nach aussen (symmetrisch gespiegelt)
for g in (15, 45, 75, 105, 135, 165, 255, 285):
    w = math.radians(g); x, y = 2320 + 34 * math.cos(w), 560 + 34 * math.sin(w); p = [(x, y)]
    while y > -20 and math.hypot(x - 2320, y - 880) > 34:
        a, b = feld(x, y); a, b = feld(x + 2 * a, y + 2 * b); x += 4 * a; y += 4 * b; p.append((x, y))
    if y < 0:
        feldlinie(p, len(p) // 2)
        feldlinie([(a, 1440 - b) for a, b in reversed(p)], len(p) // 2)
    else:
        feldlinie(p, len(p) // 2)
for a, b, s in q:
    t.append(f'<circle cx="{a}" cy="{b}" r="32" fill="{"#d1495b" if s > 0 else BL}" stroke="{O}" stroke-width="7"/>' + linie(f'M{a-14} {b}h28' + (f'M{a} {b-14}v28' if s > 0 else ''), '#fff', 7))
# Informatik oben: Binaerbaum
def baum(x, y, br, tiefe):
    if tiefe:
        for s in (-1, 1):
            t.append(linie(f'M{x} {y}L{x + s * br} {y + 120}', BL, 7)); baum(x + s * br, y + 120, br / 2, tiefe - 1)
    t.append(f'<circle cx="{x}" cy="{y}" r="24" fill="#fff" stroke="{BL}" stroke-width="8"/>')
baum(1280, 80, 360, 3)
# Unten: drei Heftruecken in den Fachfarben
for i, f in enumerate((GR, OR, BL)):
    t.append(f'<rect x="{560 + i * 490}" y="1130" width="460" height="400" rx="16" fill="{f}"/><rect x="{560 + i * 490}" y="1130" width="36" height="400" fill="#000" opacity=".2"/><rect x="{640 + i * 490}" y="1190" width="330" height="140" rx="5" fill="#fff"/>')
    t.append(text([(('Mathe', 'Physik', 'Informatik')[i], O)], 805 + i * 490, 1277, 48))
# Mitte: Elefant mit Sprechblase (sicherer Bereich x 507-2053, y 509-931)
t.append(f'<g transform="translate(505 488) scale(.565)">{fig}</g>')
t.append(f'<path d="M1050 530H1990Q2030 530 2030 570V760Q2030 800 1990 800H1050Q1010 800 1010 760L888 800L1010 700V570Q1010 530 1050 530Z" fill="#fff" stroke="{O}" stroke-width="10" stroke-linejoin="round"/>')
t.append(text([('Ma', GR), ('Ph', OR), ('Inf', BL)], 1520, 735, 205))
t.append(text([('Mathe, Physik und Informatik', O)], 1520, 890, 60))
ziel = H.parent / 'youtube' / 'maphinf-banner.svg'
ziel.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2560 1440" width="2560" height="1440">{"".join(t)}</svg>')
