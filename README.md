# PostureMed AI – Computer Vision Based Physiotherapy Assessment Platform

![License](https://img.shields.io/badge/License-MIT-yellow)
![Stars](https://img.shields.io/github/stars/gurleen26/Patient-Posture-Monitoring?style=social)
![Python](https://img.shields.io/badge/Python-3.10+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-latest-teal)
![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10.35-green)

PostureMed AI is an intelligent physiotherapy assessment platform that uses MediaPipe BlazePose, FastAPI, OpenCV, and LLM-powered clinical feedback to evaluate patient posture in real time from live camera streams, images, and videos.

---

## Features

- Real-time posture monitoring using webcam
- Image and video posture assessment
- MediaPipe BlazePose (33 landmark detection)
- Exercise-specific posture evaluation
- Joint angle calculation for knees, spine, and shoulders
- Bilateral asymmetry detection
- Temporal smoothing to reduce landmark jitter
- Landmark visibility filtering
- AI-generated clinical feedback using Llama 3.3-70B (Groq API)
- Voice correction feedback using pyttsx3
- Patient session history stored in SQLite
- Interactive clinical dashboard
- REST API built with FastAPI
- WebSocket live streaming
- PDF report generation (if implemented)

---

## Screenshots

![Dashboard Screenshot](screenshots/main.png)

![Live Camera ](screenshots/camera.png)

![Upload Analysis](screenshots/upload.png)

![Patients](screenshots/patients.png)


---

## Tech Stack

| Technology | Purpose |
|---|---|
| FastAPI | REST API |
| MediaPipe BlazePose | Pose estimation |
| OpenCV | Image processing |
| NumPy | Angle computation |
| SQLite | Patient session storage |
| WebSocket | Live video streaming |
| Groq API | LLM inference |
| Llama 3.3-70B | Clinical feedback |
| HTML/CSS/JavaScript | Frontend |
| pyttsx3 | Voice feedback |

---

## Architecture

```
Camera / Image / Video
        │
        ▼
MediaPipe BlazePose
        │
        ▼
Joint Angle Calculation
        │
        ▼
Exercise Analyzer
        │
        ├────────────► SQLite
        │
        ├────────────► Groq LLM
        │
        ▼
FastAPI
        │
        ▼
Clinical Dashboard
```

---

## Project Structure

```
Patient-Posture-Monitoring/
├── backend/
│   ├── ai/
│   ├── api/
│   ├── core/
│   └── database/
├── frontend/
├── models/
├── output/
├── requirements.txt
└── README.md
```

---

## Installation

```bash
git clone https://github.com/gurleen26/Patient-Posture-Monitoring.git
cd Patient-Posture-Monitoring
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # Mac/Linux
pip install -r requirements.txt
```

---

## Usage

### Web mode (recommended)
```bash
uvicorn backend.api.api:app --reload --host 0.0.0.0 --port 8000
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
    "squat":    {"knee_min": 80, "knee_max": 110, "spine_min": 140},
    "standing": {"knee_min": 165, "knee_max": 180, "spine_min": 160},
    "lunge":    {"knee_min": 80, "knee_max": 105, "spine_min": 155},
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

## AI Clinical Feedback

PostureMed AI integrates the Groq API with Llama 3.3-70B to automatically generate physiotherapy recommendations based on detected posture errors, measured joint angles, posture score, confidence, and exercise type.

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

## Deployment

- AWS EC2 (Ubuntu)
- Nginx reverse proxy
- Uvicorn ASGI server
- Systemd service

---

## Limitations

- Designed primarily for side-view assessment
- Rule-based thresholds rather than clinician-trained ML models
- Single-person pose estimation
- Performance depends on lighting and camera angle

---

## Future work

- Multi-patient authentication
- Cloud deployment on AWS EC2
- PostgreSQL database
- Rep counting
- Exercise recommendation engine
- Mobile application
- Fine-tuned clinical posture model

---

## Academic context

Built as a B.Tech Computer Vision project demonstrating:
real-time human pose estimation, geometric angle computation,
bilateral body analysis, and clinical feedback generation.

---

## License

MIT License — free to use for academic and research purposes.