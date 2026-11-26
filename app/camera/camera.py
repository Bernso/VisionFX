import cv2

class Camera():
    """Manages web cam connection and frame captures"""
    def __init__(self, camera_index: int = 0):
        self.camera_index = camera_index # default is usualy 0
        self.capture: cv2.VideoCapture | None = None
    
    
    def open(self) -> bool:
        """Connects to the selected webcam, returns success"""
        if self.is_open():
            self.release()
            
        self.capture = cv2.VideoCapture(self.camera_index)

        if not self.is_open():
            self.release()
            return False
        
        return True
    
    
    def read_frame(self) -> cv2.typing.MatLike | None:
        """Captures one frame from the webcam"""
        if not self.is_open():
            return None
        
        success, frame = self.capture.read()
        
        if not success:
            return None
        
        return frame
    
    
    def is_open(self) -> bool:
        """Checks if the camera is on or not"""
        return self.capture is not None and self.capture.isOpened()
    
    
    def release(self) -> None:
        """Disconnects the camera safely"""
        if self.capture is not None:
            self.capture.release()
            self.capture = None