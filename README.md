# Viora

A simple YOLO computer vision model that detects vehicles and traffic lights in real time using screen capture.

## Setup

Keep `car.pt`, `single_monitor.py` and `multiple_monitors.py` in the same folder. Open a terminal in that folder and install the required libraries.

```bash
pip install ultralytics opencv-python mss numpy
```

## Usage

**Single monitor:** Captures a specified region of the screen. Adjust the coordinates and dimensions in the script as needed.

```bash
python single_monitor.py
```

**Multiple monitors:** Captures an entire selected monitor. Change the monitor index in the script to select another display.

```bash
python multiple_monitors.py
```

Both scripts display the detected objects in a separate window. Press **Q** while the detection window is selected to exit.

## Demo

[![Comparison with and without the model](demo/preview.jpg)](https://raw.githubusercontent.com/Krysis-ux/viora/main/demo/comparison.mp4)

[Watch the comparison](https://raw.githubusercontent.com/Krysis-ux/viora/main/demo/comparison.mp4)
