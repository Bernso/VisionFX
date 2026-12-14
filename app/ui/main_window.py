import cv2
from app.camera import Camera
from app.processing import FrameProcessor
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtWidgets import (
    QLabel, 
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
    QComboBox,
    QSplitter
)

class Section(QWidget):
    """A section in the window allowing for the user interface to be split up"""
    def __init__(self, title: str, colour: str = '#111111'):
        super().__init__()
        self.setStyleSheet(
            f"""
            QWidget#section {{
                background-color: {colour};
                border: 1px solid #2a3140;
                border-radius: 10px;
            }}
            QLabel#camera_preview {{
                background-color: #0b0e14;
                border: 1px solid #343d50;
                border-radius: 8px;
                padding: 0;
            }}
            QPushButton {{
                background-color: #293246;
                color: #f3f6fc;
                border: 1px solid #3b4963;
                border-radius: 6px;
                padding: 8px 12px;
            }}
            QPushButton:hover {{
                background-color: #394965;
            }}
            """
        )
        
        self.content_layout = QVBoxLayout(self)
        self.content_layout.addWidget(QLabel(title))
        

class MainWindow(QMainWindow):
    """The main window that is displayed when running the program"""
    def __init__(self):
        super().__init__()
        
        self.camera = Camera()
        self.frame_processor: FrameProcessor = FrameProcessor()
        self.timer = QTimer(self, interval = 33) # 30fps -> frame every 33ms
        self.timer.timeout.connect(self.update_frame)
        
        self.is_camera_running: bool = False
        
        self.setup_window()
        self.build_ui()
        self.connect_signals()
    
    
    def setup_window(self) -> None:
        """Set up the windows information without any of the content of the window"""
        self.setWindowTitle("VisionFX")
        self.resize(1540, 900)
    
    
    def build_ui(self) -> None:
        """Adds the content to the window"""
        self.splitter = QSplitter(Qt.Orientation.Horizontal)
        
        # Defined before assigned to splitter so we can add content to them
        self.settings_section = Section("Effects")
        self.camera_section = Section("Camera Preview")
        self.start_section = Section("Required Settings")

        
        # Settings section 
        self.effects_drop_down = QComboBox()
        self.effects_drop_down.addItems(["Normal", "Grayscale", "Hand Mapping"])
        self.settings_section.content_layout.addWidget(self.effects_drop_down)
        
        self.settings_section.content_layout.addStretch()
        self.apply_effects_button = QPushButton("Apply")
        self.settings_section.content_layout.addWidget(self.apply_effects_button)
        
        
        # Start Section widgets
        self.start_status_label = QLabel("Status: Stopped")
        
        self.start_button = QPushButton("Start/Stop")
        self.start_section.content_layout.addWidget(self.start_status_label)
        self.start_section.content_layout.addWidget(self.start_button)
        self.start_section.content_layout.addStretch()
        
        
        # Camera Section widgets
        self.camera_element = QLabel("Camera here")
        
        self.camera_element.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.camera_element.setMinimumSize(640, 240)
        self.camera_element.setObjectName("camera_preview") # to add styling
        self.camera_section.content_layout.addWidget(self.camera_element, stretch = 1)
        
        
        # Sorting layout out
        self.splitter.addWidget(self.settings_section)
        self.splitter.addWidget(self.camera_section)
        self.splitter.addWidget(self.start_section)
        
        self.splitter.setSizes([300, 500, 200])
        self.setCentralWidget(self.splitter)
        
        # camera_section stretch not needed because it's been stretched when the widget was added
        
        
    def resizeEvent(self, event) -> None:
        """When the window changes dimensions change the content accordingly.
        It's named like this because it wont work otherwise"""
        if hasattr(self, 'splitter'):
            if self.width() < 1200:
                self.splitter.setOrientation(Qt.Orientation.Vertical)
            else:
                self.splitter.setOrientation(Qt.Orientation.Horizontal)
        
        # print(self.width())
        super().resizeEvent(event)
        
    
    def connect_signals(self) -> None:
        """Adds methods to the elements"""
        self.start_button.clicked.connect(self.handle_start_button)
        self.apply_effects_button.clicked.connect(self.apply_effects)


    def handle_start_button(self) -> None:
        """Logic for when the start button is clicked"""
        if not self.is_camera_running:
            self.start_camera()
        else:
            self.stop_camera()
        
    
    def start_camera(self) -> None:
        """Logic for starting the camera and error handling"""
        if self.camera.open():
            self.timer.start()
            self.is_camera_running = True
            self.start_status_label.setText("Status: Running")
            
        else:
            self.start_status_label.setText("Error starting the camera")
            self.camera.release()
            self.is_camera_running = False
            
            
    def stop_camera(self) -> None:
        """Logic for stopping the camera"""
        self.timer.stop()
        self.camera.release()
        self.is_camera_running = False
        self.start_status_label.setText("Status: Stopped")
            
                
    def update_frame(self) -> None:
        """Gets a frame, converts it and updates the interface"""
        frame: cv2.typing.MatLike | None = self.camera.read_frame()
        
        if frame is None:
            return
        
        frame = self.frame_processor.process_frame(frame)
        
        rgb_code = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        height, width, channels = rgb_code.shape
        
        qimage = QImage(
            rgb_code.data, 
            width, 
            height, 
            rgb_code.strides[0],
            QImage.Format.Format_RGB888
        ).copy()
        
        # match the size to the avaliable space
        target_size = self.camera_element.contentsRect().size()
        
        # update output
        self.camera_element.setPixmap(
            QPixmap.fromImage(qimage).scaled(
                target_size,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
        )


    
    def apply_effects(self): 
        """Get the current effect and enable it"""
        effect_to_change_to = self.effects_drop_down.currentText()
        self.frame_processor.change_effect(effect_to_change_to)


