# AI-powered Physiotherapy and Rehabilitation Platform

A real-time computer vision system that monitors patient posture 
during physiotherapy exercises using a webcam or uploaded media.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10.35-green)
![FastAPI](https://img.shields.io/badge/FastAPI-latest-teal)
![OpenCV](https://img.shields.io/badge/OpenCV-latest-red)

---

## What it does

- Detects 33 body landmarks using MediaPipe BlazePose
- Calculates joint angles at knee, spine, and shoulder on both sides
- Flags incorrect posture based on exercise-specific thresholds
- Detects bilateral asymmetry between left and right body sides
- Provides real-time voice feedback using pyttsx3
- Streams live annotated webcam feed to browser via WebSocket
- Accepts image and video uploads for offline analysis
- Medical-themed web dashboard served via FastAPI

---

## Demo

| Live camera mode | Upload mode |
|---|---|
| Real-time skeleton overlay | Annotated image with angle values |
| Joint angles updating live | Clinical note and correction alerts |
| Voice correction feedback | Exercise-specific threshold analysis |

---

## Tech Stack

| Technology | Purpose |
|---|---|
| MediaPipe 0.10.35 | Pose estimation — 33 body landmarks |
| OpenCV | Video capture and frame processing |
| NumPy | Vector math and angle calculation |
| FastAPI | REST API and WebSocket server |
| Uvicorn | ASGI server |
| pyttsx3 | Offline text to speech |
| HTML/CSS/JS | Medical themed web frontend |

---

## Project Structure

```
PostureMed-CV/
├── src/
│   ├── pose.py        MediaPipe wrapper
│   ├── angles.py      Joint angle calculation + smoothing + asymmetry
│   ├── analyzer.py    Posture analysis + exercise thresholds
│   ├── feedback.py    OpenCV overlay drawing
│   ├── capture.py     Camera and file capture
│   └── voice.py       Voice feedback with cooldown
├── modes/
│   ├── live_mode.py   Terminal live camera mode
│   └── upload_mode.py Terminal upload mode
├── frontend/
│   └── posture_monitor.html
├── models/            Downloaded MediaPipe task file
├── output/            Processed results
├── api.py             FastAPI server
├── main.py            Terminal entry point
├── config.py          All settings and thresholds
└── requirements.txt
```

---

## Installation

```bash
git clone https://github.com/yourusername/PostureMed-CV.git
cd PostureMed-CV
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # Mac/Linux
pip install -r requirements.txt
```

---

## Usage

### Web mode (recommended)
```bash
uvicorn api:app --reload --host 0.0.0.0 --port 8000
```
Open `http://localhost:8000` in your browser.

### Terminal mode
```bash
python main.py
# Select 1 for live camera
# Select 2 for image/video upload
```

---

## How it works

### Angle calculation
Three landmarks define each joint angle using the dot product formula:

```
θ = arccos( (BA · BC) / (|BA| × |BC|) )
```

Where B is the middle joint and A, C are the outer points.

### Posture analysis
Each exercise has configurable angle thresholds in `config.py`:

```python
EXERCISES = {
    "squat":    {"knee_min": 70, "knee_max": 110, "spine_min": 140},
    "standing": {"knee_min": 160, "knee_max": 180, "spine_min": 155},
    "lunge":    {"knee_min": 75, "knee_max": 105, "spine_min": 150},
    # ... more exercises
}
```

### Improvements over basic MediaPipe usage
- Bilateral angle measurement (left and right sides)
- Asymmetry detection with 15° threshold
- Temporal smoothing over 8 frames
- Landmark visibility filtering at 0.5 confidence
- Exercise-specific thresholds
- Real-time voice feedback

---

## Key parameters

| Parameter | Value | Purpose |
|---|---|---|
| Visibility threshold | 0.5 | Skip unreliable landmarks |
| Smoothing buffer | 8 frames | Reduce angle jitter |
| Asymmetry threshold | 15° | Flag left-right imbalance |
| Voice cooldown | 4 seconds | Prevent message repetition |
| WebSocket FPS | ~20 | Live streaming rate |
| Max video size | 50 MB | Upload limit |

---

## Exercises supported

Standing · Squat · Lunge · Shoulder raise · Bridge · Warrior pose

---

## Limitations

- Optimised for side view — front view gives less accurate spine angles
- Thresholds are rule-based, not learned from clinical data
- No patient session history database yet
- Voice feedback requires system audio output

---

## Future work

- Patient progress database using SQLite
- Rep counter for exercise repetitions  
- 3D angle calculation using depth camera
- ML classifier replacing rule-based thresholds
- Mobile app deployment

---

## Academic context

Built as a B.Tech Computer Vision project demonstrating:
real-time human pose estimation, geometric angle computation,
bilateral body analysis, and clinical feedback generation.

---

## License

MIT License — free to use for academic and research purposes.