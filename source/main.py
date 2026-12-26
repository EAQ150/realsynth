import os
import sys
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *

dataToSend = []
currentSinger = ""

app = QApplication(sys.argv)
style = app.style()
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

playButton = QPushButton("")
playButton.setIcon(style.standardIcon(QStyle.StandardPixmap.SP_MediaPlay))
playButton.setIconSize(QSize(15, 15))
playButton.setFixedSize(30, 30)

pauseButton = QPushButton("")
pauseButton.setIcon(style.standardIcon(QStyle.StandardPixmap.SP_MediaPause))
pauseButton.setIconSize(QSize(15, 15))
pauseButton.setFixedSize(30, 30)

stopButton = QPushButton("")
stopButton.setIcon(style.standardIcon(QStyle.StandardPixmap.SP_MediaStop))
stopButton.setIconSize(QSize(15, 15))
stopButton.setFixedSize(30, 30)

topControlHeadLayout.addWidget(playButton)
topControlHeadLayout.addWidget(pauseButton)
topControlHeadLayout.addWidget(stopButton)

topControlHeadLayout.addStretch()

#horizontal bottom area
mainHWidget = QWidget()
mainHLayout = QHBoxLayout(mainHWidget)
mainHLayout.setContentsMargins(0, 0, 0, 0)
mainHLayout.setSpacing(0)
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

#the canvas
partScene = QGraphicsScene()
partCanvas = QGraphicsView(partScene)
partCanvas.setStyleSheet("background-color: #282c34; border: none;")
mainHLayout.addWidget(partCanvas)

window.resize(1200, 750)
window.show()

sys.exit(app.exec())
