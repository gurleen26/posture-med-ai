import os
os.environ["OPENCV_IO_ENABLE_OPENEXR"] = "0"
os.environ["DISPLAY"] = ""


from fastapi import (
    FastAPI,
    UploadFile,
    File,
    Query,
    WebSocket,
    WebSocketDisconnect,
    APIRouter
)
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse, FileResponse, Response
from fastapi.middleware.cors import CORSMiddleware
import cv2
import numpy as np
import mediapipe as mp
import base64

from backend.ai.llm_feedback import get_ai_feedback
from backend.ai.pose import get_pose_model, get_landmarks, draw_landmarks
from backend.ai.angles import get_all_angles, reset_smoothing
from backend.ai.analyzer import analyze_posture
from backend.ai.feedback import draw_angles, draw_status
from backend.core.config import (
    MAX_WIDTH,
    OUTPUT_TEMP,
    OUTPUT_VIDEOS,
)
from backend.core.database import (
    init_db,
    save_session,
    get_sessions
)
from dotenv import load_dotenv
load_dotenv()

# ── App setup ──────────────────────────────────────────
app = FastAPI(
    title="PostureMed AI",
    description="AI-powered physiotherapy posture analysis platform",
    version="2.0"
)

@app.get("/favicon.ico")
async def favicon():
    return Response(status_code=204)

@app.on_event("startup")
def startup():
    init_db()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Image endpoint ─────────────────────────────────────
from fastapi import Form
@app.post("/analyse/image")
async def analyse_image(
    file: UploadFile = File(...),

patient_name: str = Form(...),

patient_id: str = Form(...),

age: int = Form(...),

gender: str = Form(...),

session_number: str = Form(...),

exercise: str = Query(default="standing")
):
    contents = await file.read()
    nparr    = np.frombuffer(contents, np.uint8)
    frame    = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    if frame is None:
        return JSONResponse({"error": "Could not read image"}, status_code=400)

    h, w = frame.shape[:2]
    if w > MAX_WIDTH:
        scale = MAX_WIDTH / w
        frame = cv2.resize(frame, (MAX_WIDTH, int(h * scale)))

    pose     = get_pose_model(static_image_mode=True)
    rgb      = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
    results  = pose.detect(mp_image)
    frame    = draw_landmarks(frame, results)
    landmarks = get_landmarks(results)

    if not landmarks:
        try:
            pose.close()
        except:
            pass
        return JSONResponse({"error": "No person detected in image"}, status_code=422)

    reset_smoothing()
    angles   = get_all_angles(landmarks)
    analysis = analyze_posture(angles, exercise=exercise)
    print(angles)
    print(analysis)

    print("\n" + "=" * 60)
    print("POSTURE ANALYSIS")
    print("=" * 60)
    print(f"Exercise   : {exercise}")
    print(f"Score      : {analysis['score']}/100")
    print(f"Status     : {analysis['status']}")
    print(f"Severity   : {analysis['severity']}")
    print(f"Confidence : {analysis['confidence']}%")
    print(f"Issues     : {analysis['issues']}")
    print("=" * 60 + "\n")
    frame    = draw_angles(frame, angles)
    frame    = draw_status(frame, analysis)

    _, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 85])
    img_b64   = base64.b64encode(buffer).decode('utf-8')

    try:
        pose.close()
    except:
        pass

    try:
        ai_feedback = get_ai_feedback(angles, exercise, analysis)
    except Exception as e:
        print("LLM Error:", e)
        ai_feedback = "AI feedback currently unavailable."

    save_session(
     patient_name,

    patient_id,

    age,

    gender,

    session_number,

    exercise,

    analysis,

    angles,

    ai_feedback
)

    return JSONResponse({
    "success": True,

    "exercise": exercise,

    "angles": angles,

    "analysis": analysis,

    "ai_feedback": ai_feedback,

    "image": f"data:image/jpeg;base64,{img_b64}"
})

# ── Video endpoint ─────────────────────────────────────
@app.post("/analyse/video")
async def analyse_video(
    file: UploadFile = File(...),

patient_name: str = Form(...),

patient_id: str = Form(...),

age: int = Form(...),

gender: str = Form(...),

session_number: str = Form(...),

exercise: str = Query(default="standing")
):
    MAX_VIDEO_SIZE_MB = 50
    content = await file.read()
    if len(content) > MAX_VIDEO_SIZE_MB * 1024 * 1024:
        return JSONResponse(
            {"error": f"File too large. Maximum size is {MAX_VIDEO_SIZE_MB}MB"},
            status_code=413
        )

    os.makedirs(OUTPUT_TEMP, exist_ok=True)
    os.makedirs(OUTPUT_VIDEOS, exist_ok=True)

    temp_path = OUTPUT_TEMP / file.filename
    out_path = OUTPUT_VIDEOS / f"annotated_{file.filename}"

    with open(str(temp_path), "wb") as f:
        f.write(content)

    pose   = get_pose_model(static_image_mode=False)
    cap    = cv2.VideoCapture(str(temp_path))

    orig_w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    orig_h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps    = int(cap.get(cv2.CAP_PROP_FPS)) or 30

    if orig_w > MAX_WIDTH:
        scale  = MAX_WIDTH / orig_w
        save_w = MAX_WIDTH
        save_h = int(orig_h * scale)
    else:
        save_w, save_h = orig_w, orig_h

    writer = cv2.VideoWriter(
        str(out_path),
        cv2.VideoWriter_fourcc(*'mp4v'),
        fps, (save_w, save_h)
    )

    timestamp     = 0
    last_angles   = {}
    last_analysis = {"status": "No person detected", "issues": []}

    reset_smoothing()

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame    = cv2.resize(frame, (save_w, save_h))
        rgb      = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        timestamp += 1
        results  = pose.detect_for_video(mp_image, timestamp)
        frame    = draw_landmarks(frame, results)
        landmarks = get_landmarks(results)

        if landmarks:
            last_angles   = get_all_angles(landmarks)
            last_analysis = analyze_posture(last_angles, exercise=exercise)

            print("\n" + "=" * 60)
            print("VIDEO POSTURE ANALYSIS")
            print("=" * 60)
            print(f"Exercise   : {exercise}")
            print(f"Score      : {last_analysis['score']}/100")
            print(f"Status     : {last_analysis['status']}")
            print(f"Severity   : {last_analysis['severity']}")
            print(f"Confidence : {last_analysis['confidence']}%")
            print(f"Issues     : {last_analysis['issues']}")
            print("=" * 60 + "\n")
            frame = draw_angles(frame, last_angles)
            

        writer.write(frame)

    cap.release()
    writer.release()

    try:
        pose.close()
    except:
        pass

    try:
        os.remove(str(temp_path))
    except OSError as e:
        print(f"Could not delete temp file: {e}")

    try:
        ai_feedback = get_ai_feedback(last_angles, exercise, last_analysis)
    except Exception as e:
        print("LLM Error:", e)
        ai_feedback = "AI feedback currently unavailable."

    save_session(

    patient_name,

    patient_id,

    age,

    gender,

    session_number,

    exercise,

    last_analysis,

    last_angles,

    ai_feedback
)

    return JSONResponse({
    "success": True,

    "exercise": exercise,

    "angles": last_angles,

    "analysis": last_analysis,

    "ai_feedback": ai_feedback,

    "video_url": f"/output/annotated_videos/annotated_{file.filename}"
})

# ── WebSocket live feed ────────────────────────────────
@app.websocket("/ws/live")
async def live_feed(websocket: WebSocket):
    await websocket.accept()
    pose      = get_pose_model(static_image_mode=False)
    exercise  = "standing"
    timestamp = 0
    reset_smoothing()

    try:
        while True:
            data = await websocket.receive_json()

            frame_bytes = base64.b64decode(data["frame"])
            nparr       = np.frombuffer(frame_bytes, np.uint8)
            frame       = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

            if frame is None:
                continue

            rgb      = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
            timestamp += 1
            results  = pose.detect_for_video(mp_image, timestamp)
            frame    = draw_landmarks(frame, results)
            landmarks = get_landmarks(results)

            angles   = {}
            analysis = {"status": "No person detected", "issues": []}

            if landmarks:
                angles   = get_all_angles(landmarks)
                analysis = analyze_posture(angles, exercise=exercise)
                frame    = draw_angles(frame, angles)
                frame    = draw_status(frame, analysis)

            _, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 60])
            img_b64   = base64.b64encode(buffer).decode('utf-8')

            await websocket.send_json({
                "image":    f"data:image/jpeg;base64,{img_b64}",
                "angles":   angles,
                "analysis": analysis
            })

    except WebSocketDisconnect:
        print("Client disconnected")
    except Exception as e:
        print(f"WebSocket error: {e}")
    finally:
        try:
            pose.close()
        except:
            pass
        reset_smoothing()

# ── Serve output files ─────────────────────────────────
app.mount("/output", StaticFiles(directory="output"), name="output")

# ── Serve frontend ─────────────────────────────────────
@app.get("/")
async def serve_frontend():
    return FileResponse("frontend/posture_monitor.html")

app.mount("/static", StaticFiles(directory="frontend"), name="static")


@app.get("/sessions")
def session_history():
    return get_sessions()