import os
import sys
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *

#region class declarations
class SingerWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.singer = ""
        self.volume = 100
        self.muted = False
        self.index = 0

        self.setStyleSheet("""
            border-bottom: 1px, #cccccc, solid;
        """)

        self.setFixedSize(300, 130)

        self.horizontalLayout = QHBoxLayout(self)
        self.singerPortrait = QLabel("No Singer Selected")
        self.horizontalLayout.addWidget(self.singerPortrait)
        self.horizontalLayout.setAlignment(self.singerPortrait, Qt.AlignmentFlag.AlignLeft)
#endregion

#region variable declarations
dataToSend = []
numOfSingers = 0
tracks = []
#endregion

#region function declarations
def addTrack():
    track = SingerWidget()
    tracks.append(track)
    singerSidebarLayout.insertWidget(singerSidebarLayout.count() - 1, track)
#endregion

app = QApplication(sys.argv)
QIcon.setThemeName("breeze")
app.styleHints().setColorScheme(Qt.ColorScheme.Light)
style = app.style()
window = QMainWindow()
window.setWindowTitle("RealSynth")

mainWidget = QWidget()
mainWidget.setStyleSheet("""
    background-color: #ffffff;
    color: black;
    margin: 0px;
""")
window.setCentralWidget(mainWidget)

#region menubar setup
mainWindowMenuBar = window.menuBar()
mainWindowMenuBar.setStyleSheet("""
    background-color: white;
    color: black;
""")
fileMenu = mainWindowMenuBar.addMenu("File")
newProjectAction = QAction("New Project", window)
fileMenu.addAction(newProjectAction)
openProjectAction = QAction("Open Project", window)
fileMenu.addAction(openProjectAction)
fileMenu.addSeparator()
installSingerAction = QAction("Install Singer", window)
fileMenu.addAction(installSingerAction)

editMenu = mainWindowMenuBar.addMenu("Edit")
undoAction = QAction("Undo", window)
editMenu.addAction(undoAction)
redoAction = QAction("Redo", window)
editMenu.addAction(redoAction)
openPreferencesAction = QAction("Preferences", window)
editMenu.addAction(openPreferencesAction)
#endregion

#region main setup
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
topControlWidget.setFixedHeight(50)
topControlWidget.setStyleSheet("""
    background-color: #ffffff;
    border-bottom: 1px solid #cccccc
""")
#endregion

#region audio pill
audioControlPill = QFrame()
audioControlPill.setFixedHeight(32)
audioControlPill.setStyleSheet("""
    QFrame{
        border-radius: 15px;
        border-color: #cccccc;
        border-style: solid;
        border-width: 1px;
    }
    QPushButton{
        border: none;
        border-radius: 15px;
        color: black;
    }
    QPushButton:pressed{
        background-color: #cccccc;
    }
    QPushButton:hover{
        background-color: #ededed;
    }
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


pillLayout = QHBoxLayout(audioControlPill)
pillLayout.setContentsMargins(0, 0, 0, 0)
pillLayout.setSpacing(0)

pillLayout.addWidget(playButton)
pillLayout.addWidget(pauseButton)
pillLayout.addWidget(stopButton)

topControlHeadLayout.addWidget(audioControlPill)
#endregion

#region bpm controller
bpmController = QSpinBox()
bpmController.setStyleSheet("""
    color: black;
""")
bpmController.setRange(20, 900)
bpmController.setValue(120)
bpmController.setFixedHeight(30)
bpmController.setSuffix(" BPM")
bpmController.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
topControlHeadLayout.addWidget(bpmController)

topControlHeadLayout.addStretch()
#endregion

#region singer sidebar
mainHWidget = QWidget()
mainHLayout = QHBoxLayout(mainHWidget)
mainHLayout.setContentsMargins(0, 0, 0, 0)
mainHLayout.setSpacing(0)
mainVLayout.addWidget(mainHWidget)

singerSidebarWidget = QWidget()
singerSidebarWidget.setFixedWidth(300)
singerSidebarWidget.setSizePolicy(
    QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding
)
singerSidebarWidget.setStyleSheet("""
    background-color: #ffffff;
    border-right: 1px solid #cccccc
""")

singerSidebarLayout = QVBoxLayout(singerSidebarWidget)
singerSidebarLayout.setContentsMargins(0, 0, 0, 0)
singerSidebarLayout.setSpacing(0)

mainHLayout.addWidget(singerSidebarWidget)
mainHLayout.setAlignment(singerSidebarWidget, Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)
#endregion

#region the canvas
partScene = QGraphicsScene()
partCanvas = QGraphicsView(partScene)
partCanvas.setStyleSheet("background-color: #eeeeee; border: none;")
mainHLayout.addWidget(partCanvas)
#endregion

window.resize(1200, 750)
window.show()

sys.exit(app.exec())
