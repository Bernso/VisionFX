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
    def __init__(self, title, colour):
        super().__init__()
        self.setStyleSheet(
            f"background-color: {colour};"
            "border: 1px solid #777;"
            "padding: 0;"
            "margin: 0;"
        )
        
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel(title))
        layout.addStretch()
        

class MainWindow(QMainWindow):
    def __init__(self):
        """Makes sure everything is actually set up"""
        super().__init__()
        
        self.setup_window()
        self.build_ui()
        # later self.connect_signals()
    
    
    def setup_window(self) -> None:
        """Set up the windows information without any of the content of the window"""
        self.setWindowTitle("VisionFX")
        self.resize(900, 600)
    
    
    def build_ui(self) -> None:
        """Adds the content to the window"""
        self.splitter = QSplitter(Qt.Orientation.Horizontal)
        
        self.splitter.addWidget(Section("Settings", "#291d38"))
        self.splitter.addWidget(Section("Camera Preview", '#bb86fc'))
        self.splitter.addWidget(Section("Start/End", "#50396D"))
        
        self.splitter.setSizes([300, 300, 300])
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
        pass



if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())
    