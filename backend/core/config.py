# =============================================================
# PostureMed — Configuration File
# =============================================================
from pathlib import Path

# ── Camera settings ───────────────────────────────────────────
CAMERA_INDEX  = 0
FRAME_WIDTH   = 1280
FRAME_HEIGHT  = 720
FPS           = 30
MAX_WIDTH     = 1280   # max resolution for processing

# ── MediaPipe settings ────────────────────────────────────────
MIN_DETECTION_CONFIDENCE = 0.5
MIN_TRACKING_CONFIDENCE  = 0.5
LANDMARK_VISIBILITY_MIN  = 0.5   # skip landmarks below this confidence

# ── Smoothing ─────────────────────────────────────────────────
SMOOTHING_BUFFER_SIZE = 8   # number of frames to average angles over

# ── Asymmetry threshold ───────────────────────────────────────
ASYMMETRY_THRESHOLD = 15    # degrees difference between left and right side

# ── Default standing posture thresholds ───────────────────────
KNEE_ANGLE_MIN     = 165
KNEE_ANGLE_MAX     = 180
SPINE_ANGLE_MIN    = 160
SHOULDER_ANGLE_MIN = 15

# ── Exercise specific thresholds ──────────────────────────────
# Each exercise defines safe angle ranges for knee, spine, shoulder
# Add more exercises here as your project grows

EXERCISES = {

    "standing": {
        "description":    "Normal standing posture — near-full knee extension, upright spine",
        "knee_min":       165,
        "knee_max":       180,
        "spine_min":      160,
        "shoulder_min":   15,
        "shoulder_max":   45,
        "asymmetry_threshold": ASYMMETRY_THRESHOLD,
    },

    "squat": {
        "description":    "Basic squat — knees at 80–100 degrees at bottom position",
        "knee_min":       80,
        "knee_max":       110,
        "spine_min":      140,   # trunk should stay fairly upright, not collapse forward
        "shoulder_min":   15,
        "shoulder_max":   60,
        "asymmetry_threshold": 15,
    },

    "lunge": {
        "description":    "Forward lunge — front knee at 80–100 degrees, torso upright",
        "knee_min":       80,
        "knee_max":       105,
        "spine_min":      155,   # torso should stay upright, not lean forward like squat
        "shoulder_min":   15,
        "shoulder_max":   45,
        "asymmetry_threshold": ASYMMETRY_THRESHOLD,
    },

    "shoulder_raise": {
        "description":    "Lateral shoulder raise — arm raised to ~90 degrees (shoulder height)",
        "knee_min":       165,
        "knee_max":       180,
        "spine_min":      165,   # torso should stay upright/stable, no swinging
        "shoulder_min":   80,
        "shoulder_max":   100,   # cap prevents flagging hyperextension/overshoot past shoulder height
        "asymmetry_threshold": ASYMMETRY_THRESHOLD,
    },

    "bridge": {
        "description":    "Glute bridge — hips raised so shoulder-hip-knee forms a near-straight line",
        "knee_min":       80,
        "knee_max":       100,   # hips/knees ~90° at top is standard cueing
        "spine_min":      160,   # hip extension should approach full at the top
        "shoulder_min":   15,
        "shoulder_max":   45,
        "asymmetry_threshold": ASYMMETRY_THRESHOLD,
    },

    "warrior": {
        "description":    "Warrior balance pose — front knee bent ~90°, deliberate forward torso lean, arms extended",
        "knee_min":       85,
        "knee_max":       110,   # warrior poses involve a bent front knee, not a straight one
        "spine_min":      100,   # intentional forward lean is correct here, kept low on purpose
        "shoulder_min":   60,
        "shoulder_max":   100,
        "asymmetry_threshold": ASYMMETRY_THRESHOLD,
    },
}

# ── Default exercise to use ────────────────────────────────────
# Change this to switch exercise context
DEFAULT_EXERCISE = "standing"

# ── Output paths ──────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent.parent.parent

OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_IMAGES = OUTPUT_DIR / "annotated_images"
OUTPUT_VIDEOS = OUTPUT_DIR / "annotated_videos"
OUTPUT_TEMP = OUTPUT_DIR / "temp"