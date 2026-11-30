"""The GlowJob Qt stylesheet on common widgets.   Run:  python qt/demo.py   (pip install PySide6)"""
import sys
from pathlib import Path

from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QGridLayout, QGroupBox, QHBoxLayout, QLabel,
                               QLineEdit, QListWidget, QProgressBar, QPushButton, QRadioButton, QSlider, QVBoxLayout,
                               QWidget)
from PySide6.QtCore import QDir, Qt

HERE = Path(__file__).resolve().parent
app = QApplication(sys.argv)
QDir.addSearchPath("glowjob", str(HERE / "icons"))   # the tick and arrow images the stylesheet uses
app.setStyleSheet((HERE / "glowjob.qss").read_text(encoding="utf-8"))

w = QWidget()
w.setWindowTitle("GlowJob Qt theme")
root = QVBoxLayout(w)
title = QLabel('<span style="color:#FFD15C">Glow</span><span style="color:#FF5EC4">Job</span>')
title.setStyleSheet("font-size: 22pt; font-weight: bold;")
root.addWidget(title)

row = QHBoxLayout()
settings = QGroupBox("Settings")
g = QGridLayout(settings)
g.addWidget(QLabel("Name"), 0, 0)
name = QLineEdit()
name.setPlaceholderText("Or describe a place…")
g.addWidget(name, 0, 1)
g.addWidget(QLabel("Size"), 1, 0)
size = QComboBox()
size.addItems(["768", "512", "1024"])
g.addWidget(size, 1, 1)
g.addWidget(QLabel("Strength"), 2, 0)
s = QSlider(Qt.Horizontal)
s.setValue(65)
g.addWidget(s, 2, 1)
r1, r2 = QRadioButton("Relight"), QRadioButton("New background")
r1.setChecked(True)
g.addWidget(r1, 3, 0, 1, 2)
g.addWidget(r2, 4, 0, 1, 2)
cb = QCheckBox("Upscale 2×")
cb.setChecked(True)
g.addWidget(cb, 5, 0, 1, 2)
row.addWidget(settings)

files = QGroupBox("Files")
v = QVBoxLayout(files)
lst = QListWidget()
lst.addItems(["IMG_0001.jpg", "IMG_0002.jpg", "IMG_0003.jpg", "portrait.png"])
lst.setCurrentRow(1)
v.addWidget(lst)
pb = QProgressBar()
pb.setValue(62)
v.addWidget(pb)
row.addWidget(files)
root.addLayout(row)

act = QHBoxLayout()
act.addWidget(QPushButton("Open…"))
cancel = QPushButton("Cancel")
cancel.setEnabled(False)
act.addWidget(cancel)
act.addStretch()
go = QPushButton("▶  Process")
go.setProperty("primary", True)
act.addWidget(go)
root.addLayout(act)

w.resize(640, 420)
w.show()
if "--shot" in sys.argv:   # used by the repo's tests: save a screenshot and quit
    app.processEvents()
    w.grab().save(sys.argv[sys.argv.index("--shot") + 1])
    sys.exit(0)
sys.exit(app.exec())
