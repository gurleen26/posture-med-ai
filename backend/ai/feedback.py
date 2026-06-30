import cv2

# ===============================
# Colors
# ===============================

GREEN = (0, 200, 0)
RED = (0, 0, 220)
YELLOW = (0, 220, 255)
BLUE = (255, 180, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

FONT = cv2.FONT_HERSHEY_SIMPLEX


DISPLAY_ANGLES = {
    "left_knee": "Left Knee",
    "right_knee": "Right Knee",
    "spine": "Spine",
    "shoulder": "Left Shoulder",
    "right_shoulder": "Right Shoulder",
}


# ===========================================
# Draw measured joint angles
# ===========================================

def draw_angles(frame, angles):

    y = 35

    for key, label in DISPLAY_ANGLES.items():

        value = angles.get(key)

        if value is None:
            continue

        text = f"{label}: {value:.1f} deg"

        cv2.putText(
            frame,
            text,
            (20, y),
            FONT,
            0.65,
            BLACK,
            4
        )

        cv2.putText(
            frame,
            text,
            (20, y),
            FONT,
            0.65,
            WHITE,
            2
        )

        y += 30

    return frame


# ===========================================
# Draw posture analysis panel
# ===========================================

def draw_status(frame, analysis, ai_summary=""):

    h, w = frame.shape[:2]

    score = analysis.get("score", 0)
    confidence = analysis.get("confidence", 0)
    severity = analysis.get("severity", "Unknown")
    status = analysis.get("status", "Unknown")
    issues = analysis.get("issues", [])

    if score >= 90:
        status_color = GREEN
    elif score >= 75:
        status_color = YELLOW
    else:
        status_color = RED

    panel_height = 190 + (len(issues) * 26)

    overlay = frame.copy()

    cv2.rectangle(
        overlay,
        (10, h - panel_height - 10),
        (520, h - 10),
        (35, 35, 35),
        -1
    )

    cv2.addWeighted(
        overlay,
        0.65,
        frame,
        0.35,
        0,
        frame
    )

    x = 25
    y = h - panel_height + 25

    cv2.putText(
        frame,
        "POSTUREMED AI",
        (x, y),
        FONT,
        0.75,
        BLUE,
        2
    )

    y += 35

    cv2.putText(
        frame,
        f"Score : {score}/100",
        (x, y),
        FONT,
        0.60,
        WHITE,
        2
    )

    y += 28

    cv2.putText(
        frame,
        f"Status : {status}",
        (x, y),
        FONT,
        0.60,
        status_color,
        2
    )

    y += 28

    cv2.putText(
        frame,
        f"Severity : {severity}",
        (x, y),
        FONT,
        0.60,
        WHITE,
        2
    )

    y += 28

    cv2.putText(
        frame,
        f"Confidence : {confidence}%",
        (x, y),
        FONT,
        0.60,
        WHITE,
        2
    )

    y += 35

    cv2.putText(
        frame,
        "Detected Issues",
        (x, y),
        FONT,
        0.60,
        YELLOW,
        2
    )

    y += 28

    if len(issues) == 0:

        cv2.putText(
            frame,
            "✓ Excellent posture detected",
            (x, y),
            FONT,
            0.55,
            GREEN,
            2
        )

        y += 25

    else:

        for issue in issues[:4]:

            cv2.putText(
                frame,
                "• " + issue,
                (x, y),
                FONT,
                0.52,
                WHITE,
                2
            )

            y += 24

    # ===========================
    # AI Summary
    # ===========================

    if ai_summary:

        y += 15

        cv2.putText(
            frame,
            "AI Summary",
            (x, y),
            FONT,
            0.60,
            BLUE,
            2
        )

        y += 25

        summary = ai_summary.split(".")[0]

        if len(summary) > 75:
            summary = summary[:75] + "..."

        cv2.putText(
            frame,
            summary,
            (x, y),
            FONT,
            0.48,
            WHITE,
            2
        )

    return frame