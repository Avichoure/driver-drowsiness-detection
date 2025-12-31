# Driver Drowsiness Detection System

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.8.0-red.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## Overview

Driver Drowsiness Detection System is a complete solution with two parts:
- **Part 1**: Software-based detection using OpenCV + Dlib
- **Part 2**: IoT-based hardware alert system using ESP8266

## Architecture

```
Camera → Python Detection → HTTP Request → ESP8266 → Buzzer + LED
```

## Features

### Part 1 - Software Based
- Real-time Face Detection using dlib's CNN detector
- Eye Tracking with Eye Aspect Ratio (EAR) calculation
- Visual alert on screen
- Audio alarm using playsound

### Part 2 - IoT Based
- Wi-Fi connected ESP8266 (NodeMCU)
- Hardware buzzer for audio alert
- LED indicator for visual alert
- HTTP-based communication

## Hardware Requirements

| Component | Purpose |
| ------------------- | -------------------- |
| ESP8266 (NodeMCU) | Wi-Fi IoT controller |
| Buzzer | Alert sound |
| LED + 220Ω resistor | Visual alert |
| Jumper wires | Connections |
| USB cable | Power & programming |

## Circuit Connections

| ESP8266 Pin | Component |
| -------------- | -------------------- |
| D1 | Buzzer (+) |
| D2 | LED (+) |
| GND | Buzzer (–) & LED (–) |
| LED → resistor | In series |

## Requirements

- Python 3.8+
- OpenCV
- dlib
- scipy
- imutils
- playsound
- requests

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd driver_drowsiness_detection

# Install Python dependencies
pip install -r requirements.txt

# For dlib installation on macOS
pip install cmake
pip install dlib

# Download dlib's shape predictor model
# Place "shape_predictor_68_face_landmarks.dat" in the project folder
```

## Part 1 - Software Usage

```bash
python drowsiness_detection.py
```

Press 'q' to exit the application.

## Part 2 - IoT Setup

### 1. Upload ESP8266 Code
- Open `esp8266_alert.ino` in Arduino IDE
- Update WiFi credentials:
```cpp
const char* ssid = "YOUR_WIFI_NAME";
const char* password = "YOUR_WIFI_PASSWORD";
```
- Upload to NodeMCU

### 2. Configure Python
- Update IP address in `iot_integration.py`:
```python
ESP8266_IP_ADDRESS = "http://192.168.x.x"  # Your ESP8266 IP
```

### 3. Run IoT Integration
```bash
python iot_integration.py
```

## Configuration

Adjust these parameters in the code:
- `EAR_THRESHOLD`: Eye Aspect Ratio threshold (default: 0.25)
- `DROWSY_TIME`: Consecutive frames before alert (default: 20)

## Files

| File | Description |
|------|-------------|
| `drowsiness_detection.py` | Part 1: Software-based detection |
| `iot_integration.py` | Part 2: IoT alert integration |
| `esp8266_alert.ino` | Part 2: ESP8266 Arduino code |

## Author

**Avishkar Choure**

## License

MIT License

