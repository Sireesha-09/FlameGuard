# FlameGuard

FlameGuard is a real-time fire and smoke detection application built with Python, OpenCV, and YOLOv8. It captures live video from a webcam, identifies fire with a trained Ultralytics model, and triggers visual and audio alerts while recording evidence.

## Features

- Live webcam-based fire and smoke detection
- YOLOv8 object detection with configurable confidence threshold
- Fire confirmation across multiple consecutive frames to reduce false alerts
- On-screen bounding boxes and confidence labels
- Alarm sound when fire is confirmed
- Automatic capture of a fire image
- Automatic recording of a 10-second evidence video
- Optional Telegram photo and video notifications
- HSV fire-color masking utility for additional color-based analysis

## Project Structure

```text
FlameGuard/
├── detection/
│   ├── fire_color_detector.py   # HSV-based fire color segmentation
│   ├── video_capture.py         # Webcam capture and display loop
│   └── yolo_fire_detector.py    # YOLO detection and alert workflow
├── models/
│   └── fire_smoke_model.pt      # Trained fire/smoke detection model
├── fire_evidence/               # Captured alert images and videos
├── static/                      # Static web assets (reserved)
├── templates/                   # Web templates (reserved)
├── alerts/                      # Alert resources (reserved)
├── database/                    # Database files (reserved)
├── util/                        # Utility modules (reserved)
├── test_image.py                # Run detection on a single image
├── test_video.py                # Webcam entry point placeholder
├── alarm.mp3                    # Alert sound
├── fire_test.png                # Sample test image
└── requirements.txt
```

## Requirements

- Windows 10/11, macOS, or Linux
- Python 3.9 or newer
- A working webcam
- Internet access only if Telegram alerts are enabled

Python dependencies include OpenCV, NumPy, Flask, Ultralytics, Twilio, and python-dotenv. The detector also uses Pygame for alarm playback and Requests for Telegram notifications.

## Installation

Clone or download the repository, open a terminal in the project directory, and create a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install pygame requests
```

For PowerShell, if script execution is blocked:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

## Usage

### Run live detection

```powershell
python detection/yolo_fire_detector.py
```

Press `q` to close the webcam window.

### Test detection with an image

Place an image at `fire_test.png`, then run:

```powershell
python test_image.py
```

## Detection Settings

The primary settings are in `detection/yolo_fire_detector.py`:

| Setting | Default | Description |
|---|---:|---|
| `CONF_THRESHOLD` | `0.6` | Minimum model confidence for a detection |
| `FRAME_CONFIRMATION` | `5` | Consecutive fire frames required before alerting |
| `ALERT_COOLDOWN` | `20` seconds | Minimum time between alerts |
| `TELEGRAM_ENABLED` | `True` | Enables or disables Telegram notifications |

## Telegram Alerts

Telegram credentials should not be committed to source control. Add a bot token and chat ID to a `.env` file, for example:

```env
TELEGRAM_BOT_TOKEN=your_bot_token
TELEGRAM_CHAT_ID=your_chat_id
TELEGRAM_ENABLED=true
```

Before running a shared or published version, replace the hard-coded credential values in the Python files with environment variables loaded through `python-dotenv`.

## Safety Notice

FlameGuard is a prototype intended for experimentation and educational use. It does not replace professional fire alarms, emergency systems, or monitoring services. Detection accuracy depends on lighting, camera quality, model training, and the viewing environment. Always follow local fire-safety procedures and contact emergency services through the appropriate local emergency number.

## Future Improvements

- Secure environment-based configuration
- Configurable camera source and resolution
- Flask dashboard with live status and alert history
- Database-backed event logging
- Cloud or multi-device notifications
- Smoke, heat, and fire classification improvements
- Automated tests and CI/CD workflows
- Deployment on a local edge device or dedicated monitoring system
