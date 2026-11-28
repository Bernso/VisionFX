import cv2


class BaseEffect:
    def __init__(self):
        self.enabled: bool = False
    
    def apply(self, frame: cv2.typing.MatLike) -> cv2.typing.MatLike:
        """Processes and returns an image"""
        raise NotImplementedError
    
    def set_enabled(self, enabled: bool) -> None:
        """Changes if the effect is en/disabled"""
        self.enabled = enabled