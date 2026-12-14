import cv2
from app.processing.effects import BaseEffect

class Grayscale(BaseEffect):
    def __init__(self):
        super().__init__()
    
    def apply(self, frame: cv2.typing.MatLike) -> cv2.typing.MatLike:
        """Makes the frame gray"""
        return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        