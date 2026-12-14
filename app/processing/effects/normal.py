import cv2
from app.processing.effects import BaseEffect

class Normal(BaseEffect):
    def __init__(self):
        super().__init__()
    
    def apply(self, frame: cv2.typing.MatLike) -> cv2.typing.MatLike:
        """Returns the frame without modification"""
        return frame
        