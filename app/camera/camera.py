import cv2, numpy

class Camera():
    def __init__(self):
        self.camera_index = 0 # default is usualy 0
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