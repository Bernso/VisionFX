import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication, 
    QLabel, 
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
    QSplitter
)

class Section(QWidget):
    def __init__(self, title: str, colour: str = '#111111'):
        super().__init__()
        self.setStyleSheet(
            f"""
            QWidget {{
                background-color: {colour};
                border-style: solid;
                border-radius: 5px;
                padding: 5px;
                margin: 0;
            }}

            QPushButton:hover {{
                background-color: #000000;
            }}"""
        )
        
        self.content_layout = QVBoxLayout(self)
        self.content_layout.addWidget(QLabel(title))
        self.content_layout.addStretch()
        

class MainWindow(QMainWindow):
    def __init__(self):
        """Makes sure everything is actually set up"""
        super().__init__()
        
        self.setup_window()
        self.build_ui()
        self.connect_signals()
    
    
    def setup_window(self) -> None:
        """Set up the windows information without any of the content of the window"""
        self.setWindowTitle("VisionFX")
        self.resize(900, 600)
    
    
    def build_ui(self) -> None:
        """Adds the content to the window"""
        self.splitter = QSplitter(Qt.Orientation.Horizontal)
        
        # Defined before assigned to splitter so we can add content to them
        self.settings_section = Section("Settings")
        self.camer_section = Section("Camera Preview")
        self.start_section = Section("Start/End")

        # Widgets inside of the sections
        self.start_status_label = QLabel("Status: Stopped")
        self.start_button = QPushButton("Start/Stop")
        
        # Adding the widgets to the sections
        self.start_section.content_layout.addWidget(self.start_status_label)
        self.start_section.content_layout.addWidget(self.start_button)
        
        
        # Defining their places in the 
        self.splitter.addWidget(self.settings_section)
        self.splitter.addWidget(self.camer_section)
        self.splitter.addWidget(self.start_section)
        
        self.splitter.setSizes([400, 500, 200])
        self.setCentralWidget(self.splitter)
        
        
    def resizeEvent(self, event) -> None:
        """When the window changes dimensions change the content accordingly.
        It's named like this because it wont work otherwise"""
        if hasattr(self, 'splitter'):
            if self.width() < 800:
                self.splitter.setOrientation(Qt.Orientation.Vertical)
            else:
                self.splitter.setOrientation(Qt.Orientation.Horizontal)
        
        # print(self.width())
        super().resizeEvent(event)
        
    
    def connect_signals(self) -> None:
        self.start_button.clicked.connect(self.handle_start_button)

    def handle_start_button(self) -> None:
        """Logic for when the start button is clicked"""
        current_text = self.start_status_label.text()
        new_text = "Status: " + ("Running" if "Stopped" in current_text else "Stopped")
        self.start_status_label.setText(new_text)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())
    