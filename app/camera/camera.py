import cv2, numpy

class Camera():
    def __init__(self, camera_index: int = 0):
        self.camera_index = camera_index # default is usualy 0
        self.capture = None
        self.is_open_value: bool = False
    
    def open(self):
        """Connects to the selected webcam"""
    
    def read_frame(self):
        """Captures one frame from the webcam"""
    
    def is_open(self) -> bool:
        """Checks if the camera is on or not"""
        return self.is_open_value
    
    def release(self):
        """Disconnects the camera safely"""