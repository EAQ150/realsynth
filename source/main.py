import os
import sys
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *
import vsim.additive

dataToSend = []
currentSinger = ""

app = QApplication(sys.argv)
window = QMainWindow()
window.setWindowTitle("RealSynth")

mainWidget = QWidget()
mainWidget.setStyleSheet("""
    background-color: #ffffff;
    color: #ffffff;
    margin: 0px;
""")
window.setCentralWidget(mainWidget)

mainLayout = QHBoxLayout(mainWidget)
mainLayout.setContentsMargins(0, 0, 0, 0)

innerMainWidget = QWidget()
mainLayout.addWidget(innerMainWidget)

mainVLayout = QVBoxLayout(innerMainWidget)
mainVLayout.setContentsMargins(0, 0, 0, 0)

topControlWidget = QWidget()
mainVLayout.addWidget(topControlWidget)
mainVLayout.setAlignment(topControlWidget, Qt.AlignmentFlag.AlignTop)

topControlHeadLayout = QHBoxLayout()
topControlWidget.setLayout(topControlHeadLayout)
topControlWidget.setFixedHeight(100)
topControlWidget.setStyleSheet("""
    background-color: #1e2128;
""")

window.resize(1200, 750)
window.show()

sys.exit(app.exec())
