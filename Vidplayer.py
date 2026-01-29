import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QSlider, QLabel, QFileDialog, 
                             QStyle, QGraphicsDropShadowEffect, QFrame)
from PyQt5.QtMultimedia import QMediaPlayer, QMediaContent
from PyQt5.QtMultimediaWidgets import QVideoWidget
from PyQt5.QtCore import Qt, QUrl
from PyQt5.QtGui import QColor, QPalette

class LiquidVideoPlayer(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt5 - Liquid Theme Player")
        self.resize(1000, 700)

        # Initialize Media Player
        self.mediaPlayer = QMediaPlayer(None, QMediaPlayer.VideoSurface)
        self.videoWidget = QVideoWidget()

        self.create_ui()

        self.mediaPlayer.setVideoOutput(self.videoWidget)

        # Signals
        self.mediaPlayer.stateChanged.connect(self.mediaStateChanged)
        self.mediaPlayer.positionChanged.connect(self.positionChanged)
        self.mediaPlayer.durationChanged.connect(self.durationChanged)
        self.mediaPlayer.error.connect(self.handleErrors)

        self.apply_theme()

    def create_ui(self):
        centralWidget = QWidget(self)
        self.setCentralWidget(centralWidget)

        # Main Layout
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Video Area
        videoContainer = QWidget()
        videoLayout = QVBoxLayout()
        videoLayout.setContentsMargins(10, 10, 10, 0)
        videoLayout.addWidget(self.videoWidget)
        videoContainer.setLayout(videoLayout)
        
        # Transparent video background
        palette = self.videoWidget.palette()
        palette.setColor(palette.Window, Qt.transparent)
        self.videoWidget.setPalette(palette)
        self.videoWidget.setAttribute(Qt.WA_OpaquePaintEvent)

        layout.addWidget(videoContainer, stretch=1)

        # Controls Container
        self.controls = QWidget()
        self.controls.setFixedHeight(140)
        self.controls.setObjectName("ControlsBar")
        
        # Shadow effect for the bar
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 80))
        shadow.setOffset(0, -5)
        self.controls.setGraphicsEffect(shadow)

        controlsLayout = QVBoxLayout()
        controlsLayout.setContentsMargins(20, 15, 20, 15)
        self.controls.setLayout(controlsLayout)

        # Seek Slider
        self.positionSlider = QSlider(Qt.Horizontal)
        self.positionSlider.setRange(0, 0)
        self.positionSlider.setCursor(Qt.PointingHandCursor)
        self.positionSlider.sliderMoved.connect(self.setPosition)
        controlsLayout.addWidget(self.positionSlider)

        # Buttons Layout (Horizontal)
        btnsLayout = QHBoxLayout()
        btnsLayout.setSpacing(12)

        # 1. Open Button
        self.openBtn = QPushButton(" Open")
        self.openBtn.setCursor(Qt.PointingHandCursor)
        self.openBtn.setFixedWidth(80)
        self.openBtn.clicked.connect(self.openFile)
        
        # 2. Speed Controls Group
        self.speedDownBtn = QPushButton()
        self.speedDownBtn.setIcon(self.style().standardIcon(QStyle.SP_ArrowDown))
        self.speedDownBtn.setToolTip("Slow Down")
        self.speedDownBtn.setFixedSize(32, 32)
        self.speedDownBtn.clicked.connect(self.speed_down)

        self.speedLabel = QLabel("1.0x")
        self.speedLabel.setStyleSheet("color: #e0f7fa; font-weight: bold; border: none;")
        self.speedLabel.setFixedWidth(40)
        self.speedLabel.setAlignment(Qt.AlignCenter)

        self.speedUpBtn = QPushButton()
        self.speedUpBtn.setIcon(self.style().standardIcon(QStyle.SP_ArrowUp))
        self.speedUpBtn.setToolTip("Speed Up")
        self.speedUpBtn.setFixedSize(32, 32)
        self.speedUpBtn.clicked.connect(self.speed_up)

        # 3. Transport Controls (Bubbles)
        self.backwardBtn = QPushButton()
        self.backwardBtn.setIcon(self.style().standardIcon(QStyle.SP_MediaSeekBackward))
        self.backwardBtn.setToolTip("Rewind 10s")
        self.backwardBtn.setCursor(Qt.PointingHandCursor)
        self.backwardBtn.clicked.connect(self.rewind_video)
        self.backwardBtn.setFixedSize(45, 45) # Round Bubble

        self.playBtn = QPushButton()
        self.playBtn.setEnabled(False)
        self.playBtn.setIcon(self.style().standardIcon(QStyle.SP_MediaPlay))
        self.playBtn.setIconSize(self.playBtn.sizeHint() * 1.5)
        self.playBtn.setCursor(Qt.PointingHandCursor)
        self.playBtn.clicked.connect(self.play_video)
        self.playBtn.setFixedSize(70, 70) # Large Round Bubble

        self.forwardBtn = QPushButton()
        self.forwardBtn.setIcon(self.style().standardIcon(QStyle.SP_MediaSeekForward))
        self.forwardBtn.setToolTip("Forward 10s")
        self.forwardBtn.setCursor(Qt.PointingHandCursor)
        self.forwardBtn.clicked.connect(self.forward_video)
        self.forwardBtn.setFixedSize(45, 45) # Round Bubble

        # 4. Volume and Time
        self.timeLabel = QLabel("00:00 / 00:00")
        self.timeLabel.setStyleSheet("color: #b2ebf2; font-family: monospace; font-size: 12px;")

        self.volumeSlider = QSlider(Qt.Horizontal)
        self.volumeSlider.setRange(0, 100)
        self.volumeSlider.setValue(50)
        self.volumeSlider.setFixedWidth(100)
        self.volumeSlider.valueChanged.connect(self.setVolume)

        # Adding to Layout
        btnsLayout.addWidget(self.openBtn)
        
        # Separator line
        line = QFrame()
        line.setFrameShape(QFrame.VLine)
        line.setStyleSheet("color: rgba(255, 255, 255, 50);")
        btnsLayout.addWidget(line)

        btnsLayout.addWidget(self.speedDownBtn)
        btnsLayout.addWidget(self.speedLabel)
        btnsLayout.addWidget(self.speedUpBtn)

        btnsLayout.addStretch() 
        
        # Center Bubbles
        btnsLayout.addWidget(self.backwardBtn)
        btnsLayout.addWidget(self.playBtn)
        btnsLayout.addWidget(self.forwardBtn)
        
        btnsLayout.addStretch()

        btnsLayout.addWidget(self.timeLabel)
        btnsLayout.addWidget(self.volumeSlider)

        controlsLayout.addLayout(btnsLayout)
        layout.addWidget(self.controls)
        centralWidget.setLayout(layout)

    def apply_theme(self):
        """Applies the Liquid/Bubble theme."""
        theme_css = """
            QMainWindow {
                /* Deep sea gradient */
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                      stop:0 #021B79, stop:1 #0575E6);
            }
            QWidget#ControlsBar {
                background-color: rgba(0, 0, 0, 100); 
                border-top: 1px solid rgba(255, 255, 255, 30);
                border-top-left-radius: 20px;
                border-top-right-radius: 20px;
            }

            /* --- SLIDERS (Water stream look) --- */
            QSlider::groove:horizontal {
                background: rgba(4, 212, 240, 0.3);
                height: 8px;
                border-radius: 4px;
            }
            QSlider::sub-page:horizontal {
                 background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                      stop:0 #005c97, stop:1 #363795);
                border-radius: 4px;
            }
            QSlider::handle:horizontal {
                background: qradialgradient(cx:0.4, cy:0.4, radius: 0.6, fx:0.4, fy:0.4,
                                            stop:0 #ffffff, stop:1 #00d2ff);
                border: 1px solid #005c97;
                width: 16px;
                height: 16px;
                margin: -4px 0;
                border-radius: 8px;
            }

            /* --- LIQUID BUTTONS (General) --- */
            QPushButton {
                /* Glossy finish - lighter on top, darker on bottom */
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                      stop:0 rgba(255, 255, 255, 50), 
                                      stop:0.5 rgba(0, 198, 255, 50),
                                      stop:1 rgba(0, 114, 255, 80));
                color: white;
                border: 1px solid rgba(178, 235, 242, 120);
                border-radius: 10px;
            }
            QPushButton:hover {
                /* Glow effect */
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                      stop:0 rgba(255, 255, 255, 120), 
                                      stop:1 rgba(0, 198, 255, 150));
                border: 1px solid rgba(255, 255, 255, 200);
            }
            QPushButton:pressed {
                background-color: rgba(0, 96, 100, 150);
            }
        """
        self.setStyleSheet(theme_css)

        # --- BUBBLE BUTTON STYLING (Play, Forward, Back) ---
        # We use Radial Gradients here to make them look like spheres/drops
        bubble_style = """
            QPushButton {
                border-radius: %dpx;
                /* Off-center radial gradient creates the 3D bubble shine */
                background: qradialgradient(cx:0.3, cy:0.3, radius: 0.8, fx:0.3, fy:0.3,
                                            stop:0 rgba(255, 255, 255, 180), 
                                            stop:0.3 rgba(0, 198, 255, 100),
                                            stop:1 rgba(0, 114, 255, 200));
                border: 1px solid rgba(255, 255, 255, 100);
            }
            QPushButton:hover {
                 background: qradialgradient(cx:0.3, cy:0.3, radius: 0.8, fx:0.3, fy:0.3,
                                            stop:0 rgba(255, 255, 255, 255), 
                                            stop:0.3 rgba(0, 225, 255, 180),
                                            stop:1 rgba(0, 114, 255, 255));
                border: 2px solid rgba(255, 255, 255, 200);
            }
            QPushButton:pressed {
                background: qradialgradient(cx:0.5, cy:0.5, radius: 0.8, fx:0.5, fy:0.5,
                                            stop:0 rgba(0, 114, 255, 255),
                                            stop:1 rgba(0, 40, 80, 255));
            }
        """
        
        # Apply the bubble style (Play is 70px -> radius 35, Others 45px -> radius 22)
        self.playBtn.setStyleSheet(bubble_style % 35)
        self.backwardBtn.setStyleSheet(bubble_style % 22)
        self.forwardBtn.setStyleSheet(bubble_style % 22)

        # --- SPEED BUTTON STYLING ---
        # Smaller, flatter liquid style
        self.speedUpBtn.setStyleSheet("border-radius: 16px;")
        self.speedDownBtn.setStyleSheet("border-radius: 16px;")

    # --- Logic Methods (Same as before) ---
    def openFile(self):
        fileName, _ = QFileDialog.getOpenFileName(self, "Open Video", "", "Video Files (*.mp4 *.avi *.mkv *.mov *.wmv)")
        if fileName != '':
            self.mediaPlayer.setMedia(QMediaContent(QUrl.fromLocalFile(fileName)))
            self.playBtn.setEnabled(True)
            self.play_video()

    def play_video(self):
        if self.mediaPlayer.state() == QMediaPlayer.PlayingState:
            self.mediaPlayer.pause()
        else:
            self.mediaPlayer.play()

    def mediaStateChanged(self, state):
        if self.mediaPlayer.state() == QMediaPlayer.PlayingState:
            self.playBtn.setIcon(self.style().standardIcon(QStyle.SP_MediaPause))
        else:
            self.playBtn.setIcon(self.style().standardIcon(QStyle.SP_MediaPlay))

    def positionChanged(self, position):
        if not self.positionSlider.isSliderDown():
            self.positionSlider.setValue(position)
        self.update_duration_label(position)

    def durationChanged(self, duration):
        self.positionSlider.setRange(0, duration)

    def setPosition(self, position):
        self.mediaPlayer.setPosition(position)

    def setVolume(self, volume):
        self.mediaPlayer.setVolume(volume)

    def forward_video(self):
        self.mediaPlayer.setPosition(self.mediaPlayer.position() + 10000)

    def rewind_video(self):
        self.mediaPlayer.setPosition(self.mediaPlayer.position() - 10000)

    def speed_up(self):
        rate = min(self.mediaPlayer.playbackRate() + 0.1, 2.5)
        self.mediaPlayer.setPlaybackRate(rate)
        self.speedLabel.setText(f"{rate:.1f}x")

    def speed_down(self):
        rate = max(self.mediaPlayer.playbackRate() - 0.1, 0.5)
        self.mediaPlayer.setPlaybackRate(rate)
        self.speedLabel.setText(f"{rate:.1f}x")

    def update_duration_label(self, current_ms):
        seconds = (current_ms // 1000) % 60
        minutes = (current_ms // 60000)
        total_seconds = (self.mediaPlayer.duration() // 1000) % 60
        total_minutes = (self.mediaPlayer.duration() // 60000)
        self.timeLabel.setText(f"{minutes:02}:{seconds:02} / {total_minutes:02}:{total_seconds:02}")

    def handleErrors(self):
        self.playBtn.setEnabled(False)
        self.timeLabel.setText("Error: " + self.mediaPlayer.errorString())

if __name__ == '__main__':
    app = QApplication(sys.argv)
    app.setAttribute(Qt.AA_UseHighDpiPixmaps)
    player = LiquidVideoPlayer()
    player.show()
    sys.exit(app.exec_())