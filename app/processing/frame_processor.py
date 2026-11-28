import cv2


class FrameProcessor():
    def __init__(self):
        pass
    
    def process_frame(self, frame: cv2.typing.MatLike) -> cv2.typing.MatLike:
        """Changes a frame according to """
        # print("Shape:", frame.shape)
        # print("Data type:", frame.dtype)
        # print("Dimensions:", frame.ndim)
        # print("Pixel at x=100, y=50:", frame[50, 100])
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        return frame