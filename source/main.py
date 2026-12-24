import os
import sys
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *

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
mainVLayout.setSpacing(0)
mainVLayout.setAlignment(topControlWidget, Qt.AlignmentFlag.AlignTop)

topControlHeadLayout = QHBoxLayout()
topControlWidget.setLayout(topControlHeadLayout)
topControlWidget.setFixedHeight(100)
topControlWidget.setStyleSheet("""
    background-color: #1e2128;
""")


#horizontal bottom area
mainHWidget = QWidget()
mainHLayout = QHBoxLayout(mainHWidget)
mainHLayout.setContentsMargins(0, 0, 0, 0)
mainVLayout.addWidget(mainHWidget)

singerSidebarWidget = QWidget()
singerSidebarWidget.setFixedWidth(340)
singerSidebarWidget.setSizePolicy(
    QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding
)
singerSidebarWidget.setStyleSheet("""
    background-color: #1e2128;
""")


mainHLayout.addWidget(singerSidebarWidget)
mainHLayout.setAlignment(singerSidebarWidget, Qt.AlignmentFlag.AlignLeft)


window.resize(1200, 750)
window.show()

sys.exit(app.exec())
