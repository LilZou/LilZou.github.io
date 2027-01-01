"""Bilder der Anleitung zu „Schülerfotos“: nur gezeichnete Figuren und erfundene Namen aus tools/make_testdata.py.
Aufruf: ../schuelerfotos-webuntis/.venv/bin/python website-quelle/bilder/schuelerfotos.py <leerer Arbeitsordner>"""
import os, subprocess, sys, time
from pathlib import Path
os.environ |= {"QT_QPA_PLATFORM": "offscreen", "QT_SCALE_FACTOR": "1.6"}
HIER = Path(__file__).resolve().parent
PROJEKT = HIER.parents[2] / "schuelerfotos-webuntis"
sys.path[:0] = [str(PROJEKT / "src"), str(PROJEKT / "tools")]
ARBEIT = Path(sys.argv[1]).resolve()
assert ARBEIT.is_dir() and not any(ARBEIT.iterdir()), "Bitte einen leeren Arbeitsordner angeben"

# Qt zeichnet die farbigen Emojis von Noto nicht; ohne diese Schrift nimmt es die einfarbigen
(ARBEIT / "fonts.conf").write_text("""<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "fonts.dtd"><fontconfig>
<include>/etc/fonts/fonts.conf</include><selectfont><rejectfont><glob>*COLRv1*</glob></rejectfont></selectfont></fontconfig>""")
os.environ["FONTCONFIG_FILE"] = str(ARBEIT / "fonts.conf")

import make_testdata
from PIL import ImageDraw, ImageFont
# Testmarkierungen und Namen, die auf den aus der Ferne aufgenommenen Bildern verrutscht wären
WEG = ("OBEN", "WAND", "Eva Conrad", "Levi Jansen", "Mila Nowak")
make_testdata._font = lambda groesse: ImageFont.truetype(subprocess.run(
    ["fc-match", "-f", "%{file}", "Noto Sans:bold"], capture_output=True, text=True).stdout, groesse)
schreiben = ImageDraw.ImageDraw.text
ImageDraw.ImageDraw.text = lambda self, xy, text, *a, **k: None if text in WEG else schreiben(self, xy, text, *a, **k)
from PySide6.QtCore import QPoint, QRect, QSettings
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QApplication
from schuelerfotos.gui import class_view, hell_dunkel, listen_dialog, main_window as mw
from schuelerfotos.gui.ausschnitt_dialog import CropDialog

app = QApplication([])
schrift = QFont(); schrift.setFamilies(["Noto Sans", "Noto Emoji"]); app.setFont(schrift)
mw.QSettings = lambda *a: QSettings(str(ARBEIT / "einstellungen.ini"), QSettings.Format.IniFormat)
hell_dunkel.setzen(False)

def warte(n=25):
    for _ in range(n): app.processEvents(); time.sleep(.01)

def leg(name, widget, *teile):
    """Bild von widget; mit teile nur der Ausschnitt, der diese Widgets enthält."""
    warte()
    r = QRect()
    for t in teile: r = r.united(QRect(t.mapTo(widget, QPoint(0, 0)), t.size()))
    if teile and hasattr(widget, "scroll"): r = r.intersected(widget.rect())
    bild = widget.grab(r.adjusted(-8, -8, 8, 8).intersected(widget.rect()) if teile else widget.rect())
    bild.save(str(HIER / f"schuelerfotos-{name}.webp"), "webp", 84); print(name, bild.size().toTuple())

def fenster(ordner, breite, hoehe):
    w = mw.MainWindow(ordner); w.resize(breite, hoehe); w.show()
    ende = time.time() + 40
    while any(b.waiting for b in w.boards.values()) and time.time() < ende: warte(1)
    w.statusBar().showMessage(f"{len(w.classes)} Klassenordner in Fotos 2026"); w.setWindowTitle("Schülerfotos")
    return w

def klasse(w, name):
    w.class_list.setCurrentRow(list(w.classes).index(name)); warte(40)
    return w.stack.currentWidget()

def kachel(v, text):
    return next(t for t in v.tiles if t.key and hasattr(t.key, "nachname") and t.key.nachname == text)

daten = ARBEIT / "Fotos 2026"; daten.mkdir(); make_testdata.make_testdata(daten)
w = fenster(daten, 1290, 780)

v = klasse(w, "5a"); leg("fenster", w)
t = kachel(v, "Özdemir"); v.scroll.ensureWidgetVisible(t); leg("platzhalter", v, t)

v = klasse(w, "10a")
v.select(kachel(v, "Albrecht").key); leg("person", v, v.selection, v.action_remove, v.tiles[0], v.tiles[1]); v.select(None)
a, b = v.tiles[0], v.tiles[1]
v.area.show_target(b.geometry().center()); leg("tauschen", v, a, b); v.area.marker.hide()
d = CropDialog(v, v.tiles[2].item, "10a"); d.show(); leg("ausschnitt", d); d.close()

v = klasse(w, "8a"); leg("wechsel", v, *[t for t in v.tiles if not hasattr(t.key, "nachname")])
v = klasse(w, "6c"); leg("nachzuegler", v, v.tiles[0])
w.boards.clear(); w.close()

daten = ARBEIT / "Andere Schule"; daten.mkdir(); make_testdata.make_other_school(daten)
w = fenster(daten, 1180, 760)
d = listen_dialog.FormatDialog(w); d.pattern.setChecked(True); d.show(); leg("listen", d); d.close()
w.boards.clear(); w.close()
os._exit(0)
