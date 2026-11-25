from app.camera import Camera
import cv2

my_camera = Camera()

if my_camera.open():

    while my_camera.is_open():
        frame = my_camera.read_frame()

        if frame is not None:
            cv2.imshow('test frame', frame)

        # Wait for a key press
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    my_camera.release()

cv2.destroyAllWindows()