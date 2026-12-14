from app.processing.effects.grayscale import Grayscale
from app.processing.effects.normal import Normal
from app.processing.effects import BaseEffect
import cv2


class FrameProcessor():
    def __init__(self):
        self.effects: dict[str, BaseEffect] = {
            "Normal": Normal(),
            "Grayscale": Grayscale()
        }
        self.current_effect: BaseEffect | None = None
    
    def process_frame(self, frame: cv2.typing.MatLike) -> cv2.typing.MatLike:
        """Changes a frame according to """
        # print("Shape:", frame.shape)
        # print("Data type:", frame.dtype)
        # print("Dimensions:", frame.ndim)
        # print("Pixel at x=100, y=50:", frame[50, 100])
        
        if self.current_effect is not None:
            frame = self.current_effect.apply(frame)
            
        
        return frame
    
    
    def change_effect(self, effect: str):
        if self.current_effect is not None:
            self.current_effect.set_enabled(False)
            
        print(f"Before -> Current: {self.current_effect}, Change to: {effect}")
        new_affect = self.effects[effect]
        self.current_effect = new_affect
        new_affect.set_enabled(True)
        print(f"After -> Current: {self.current_effect}, Change to: {effect}")