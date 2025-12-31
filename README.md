# Driver Drowsiness Detection System

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.8.0-red.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## Overview

Driver Drowsiness Detection System is a software-based solution that uses computer vision and facial landmark detection to identify driver fatigue and prevent accidents. This is Part 1 of the project (Software-based implementation).

## Features

- **Real-time Face Detection**: Uses dlib's CNN face detector
- **Eye Tracking**: Monitors eye aspect ratio (EAR)
- **Drowsiness Alert**: Triggers alarm when driver shows signs of sleepiness
- **Visual Feedback**: Displays eye contours and drowsiness status

## How It Works

1. Captures video from webcam
2. Detects face and extracts facial landmarks
3. Calculates Eye Aspect Ratio (EAR) for both eyes
4. If EAR drops below threshold for consecutive frames, triggers alert
5. Plays alarm sound and displays alert on screen

## Requirements

- Python 3.8+
- OpenCV
- dlib
- scipy
- imutils
- playsound

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd driver_drowsiness_detection

# Install dependencies
pip install -r requirements.txt

# Download dlib's shape predictor model
# Place "shape_predictor_68_face_landmarks.dat" in the project folder
```

## Usage

```bash
python drowsiness_detection.py
```

Press 'q' to exit the application.

## Configuration

Adjust these parameters in the code:
- `EAR_THRESHOLD`: Eye Aspect Ratio threshold (default: 0.25)
- `DROWSY_TIME`: Consecutive frames before alert (default: 20)

## Part 2 - IoT Based (Coming Soon)

Part 2 will integrate IoT hardware for enhanced drowsiness detection.

## Author

**Avishkar Choure**

## License

MIT License

