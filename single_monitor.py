import cv2
import mss
import numpy as np
from ultralytics import YOLO

model = YOLO("car.pt")

with mss.mss() as sct:
    monitor = {"top": 100, "left": 0, "width": 800, "height": 600}

    while True:
        frame = np.array(sct.grab(monitor))
        frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)

        results = model(frame, conf=0.5, verbose=True)
        output = results[0].plot()

        cv2.imshow("YOLO Detection", cv2.resize(output, (640, 480)))
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

cv2.destroyAllWindows()
