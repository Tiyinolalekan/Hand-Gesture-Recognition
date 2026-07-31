# Hand-Gesture-Recognition

A computer vision project that uses OpenCV and MediaPipe to detect and recognise hand gestures in real time through a webcam feed.

## Features

- Real-time hand detection
- Hand landmark tracking using MediaPipe
- Finger tip visualisation
- Left and right hand recognition
- Gesture classification

## Supported Gestures

- Fist
- Open Palm
- Peace Sign
- Thumbs Up
- Pointing
- Middle Finger

## Technologies Used

- Python
- OpenCV
- MediaPipe

## Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/Hand-Gesture-Recognition.git
```

2. Install the required packages:

```bash
pip install opencv-python mediapipe
```

3. Run the application:

```bash
python main.py
```

## How It Works

The application captures frames from a webcam, detects hands using MediaPipe, analyses finger positions, and classifies predefined hand gestures based on the detected landmark locations.

## Future Improvements

- Additional gesture support
- Custom gesture training
- Gesture-controlled applications
- Improved recognition accuracy
  
