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
    background-color: #242834;
    color: #ffffff
""")
window.setCentralWidget(mainWidget)

mainLayout = QHBoxLayout(mainWidget)

innerMainWidget = QWidget()
mainLayout.addWidget(innerMainWidget)

mainVLayout = QVBoxLayout(innerMainWidget)


window.resize(1200, 750)
window.show()

sys.exit(app.exec())
