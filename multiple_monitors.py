import cv2
import mss
import numpy as np
from ultralytics import YOLO

model = YOLO("car.pt")

with mss.mss() as sct:
    monitor = sct.monitors[1]  # Change 1 to 2 to capture the second monitor.

    while True:
        frame = np.array(sct.grab(monitor))
        frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)

        results = model(frame, conf=0.5, verbose=True)
        output = results[0].plot()

        height = int(800 * output.shape[0] / output.shape[1])
        cv2.imshow("YOLO Detection", cv2.resize(output, (800, height)))
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

cv2.destroyAllWindows()
