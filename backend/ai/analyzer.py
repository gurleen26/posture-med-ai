# from backend.core.config import (
#     EXERCISES,
#     DEFAULT_EXERCISE,
#     ASYMMETRY_THRESHOLD,
# )


# def analyze_posture(angles, exercise=DEFAULT_EXERCISE):

#     exercise = exercise.lower()

#     issues = []

#     # -----------------------------
#     # Weighted Score
#     # -----------------------------

#     score = 0

#     FRONT_KNEE = 30
#     BACK_KNEE = 25
#     SPINE = 20
#     SHOULDER = 15
#     SYMMETRY = 10

#     ex = EXERCISES.get(exercise, EXERCISES[DEFAULT_EXERCISE])

#     left_knee = angles.get("left_knee")
#     right_knee = angles.get("right_knee")
#     spine = angles.get("spine")
#     left_shoulder = angles.get("shoulder")
#     right_shoulder = angles.get("right_shoulder")

#     shoulder = None

#     if left_shoulder is not None and right_shoulder is not None:
#         shoulder = (left_shoulder + right_shoulder) / 2
#     elif left_shoulder is not None:
#         shoulder = left_shoulder
#     elif right_shoulder is not None:
#         shoulder = right_shoulder

#     shoulder_asym = angles.get("shoulder_asymmetry")

#     # =====================================================
#     # WARRIOR POSE
#     # =====================================================

#     if exercise == "warrior":

#         # Determine front & back leg automatically

#         front_knee = None
#         back_knee = None

#         if left_knee is not None and right_knee is not None:

#             if left_knee < right_knee:
#                 front_knee = left_knee
#                 back_knee = right_knee
#             else:
#                 front_knee = right_knee
#                 back_knee = left_knee

#         # -----------------------------
#         # Front Knee
#         # -----------------------------

#         if front_knee is None:

#             issues.append("Front knee not detected")

#         else:

#             ideal = 90

#             error = abs(front_knee - ideal)

#             front_score = max(0, FRONT_KNEE - (error * 0.8))

#             score += front_score

#             if error > 12:
#                 issues.append("Front knee should be closer to 90°")

#         # -----------------------------
#         # Back Knee
#         # -----------------------------

#         if back_knee is None:

#             issues.append("Back leg not detected")

#         else:

#             error = max(0, 175 - back_knee)

#             back_score = max(0, BACK_KNEE - (error * 0.7))

#             score += back_score

#             if error > 10:
#                 issues.append("Back leg should remain straighter")

#         # -----------------------------
#         # Spine
#         # -----------------------------

#         if spine is None:

#             issues.append("Torso not detected")

#         else:

#             error = max(0, 178 - spine)

#             spine_score = max(0, SPINE - (error * 0.5))

#             score += spine_score

#             if error > 8:
#                 issues.append("Keep your torso more upright")

#         # -----------------------------
#         # Arms
#         # -----------------------------

#         if shoulder is None:

#             issues.append("Shoulders not detected")

#         else:

#             error = max(0, 175 - shoulder)

#             shoulder_score = max(0, SHOULDER - (error * 0.5))

#             score += shoulder_score

#             if error > 10:
#                 issues.append("Raise both arms parallel to the floor")

#         # -----------------------------
#         # Symmetry
#         # -----------------------------

#         if shoulder_asym is not None:

#             symmetry_score = max(0, SYMMETRY - shoulder_asym)

#             score += symmetry_score

#             if shoulder_asym > 8:
#                 issues.append("Keep both arms level")

#     # =====================================================
#     # OTHER EXERCISES
#     # =====================================================

#     else:

#         knee_min = ex["knee_min"]
#         knee_max = ex["knee_max"]
#         spine_min = ex["spine_min"]
#         shoulder_min = ex["shoulder_min"]

#         if left_knee is None:

#             issues.append("Left knee not visible")

#         else:

#             ideal = (knee_min + knee_max) / 2

#             error = abs(left_knee - ideal)

#             knee_score = max(0, 15 - error * 0.3)

#             score += knee_score

#             if error > 20:
#                 issues.append("Left knee should be closer to the ideal angle")

#         if right_knee is None:

#             issues.append("Right knee not visible")

#         else:

#             ideal = (knee_min + knee_max) / 2

#             error = abs(right_knee - ideal)

#             knee_score = max(0, 15 - error * 0.3)

#             score += knee_score

#             if error > 20:
#                 issues.append("Right knee should be closer to the ideal angle")

#         if spine is None:

#             issues.append("Spine not detected")

#         else:

#             ideal = spine_min

#             error = max(0, ideal - spine)

#             spine_score = max(0, 30 - error * 0.6)

#             score += spine_score

#             if error > 12:
#                 issues.append("Keep your spine straighter")

#        # -------------------------------------------------
#         # SHOULDER EVALUATION
#         # -------------------------------------------------

#         if exercise in ["standing", "shoulder_raise"]:

#             if shoulder is None:

#                 issues.append("Shoulders not detected")

#             else:

#                 ideal = (shoulder_min + ex["shoulder_max"]) / 2

#                 error = abs(shoulder - ideal)

#                 shoulder_score = max(0, 20 - (error * 0.4))

#                 score += shoulder_score

#                 if error > 10:

#                     if exercise == "standing":
#                         issues.append("Shoulders are not aligned")
#                     else:
#                         issues.append("Raise arms to shoulder height")

#         knee_asym = angles.get("knee_asymmetry")

#         if knee_asym is not None:

#             asym_score = max(0, 20 - knee_asym)

#             score += asym_score

#             if knee_asym > ASYMMETRY_THRESHOLD:
#                 issues.append(f"Knee asymmetry ({knee_asym:.1f}deg)")
#     score = round(max(0, min(score, 100)))
#     # =====================================================
#     # Confidence
#     # =====================================================

#     available = sum(
#     1
#     for key in [
#         "left_knee",
#         "right_knee",
#         "spine",
#         "shoulder",
#         "right_shoulder",
#     ]
#         if angles.get(key) is not None
#     )

#     confidence = round((available / 5) * 100)

#     # =====================================================
#     # Status
#     # =====================================================

#     if score >= 90:
#         status = "Excellent"
#         severity = "Very Low"

#     elif score >= 75:
#         status = "Good"
#         severity = "Low"

#     elif score >= 55:
#         status = "Needs Correction"
#         severity = "Moderate"

#     else:
#         status = "Poor"
#         severity = "High"

#     return {
#         "status": status,
#         "score": int(score),
#         "severity": severity,
#         "confidence": confidence,
#         "issues": issues,
#         "exercise": exercise,
#     }

from backend.core.config import (
    EXERCISES,
    DEFAULT_EXERCISE,
    ASYMMETRY_THRESHOLD,
)

def calculate_confidence(angles):

    available = sum(
        1
        for key in [
            "left_knee",
            "right_knee",
            "spine",
            "shoulder",
            "right_shoulder",
        ]
        if angles.get(key) is not None
    )

    return round((available / 5) * 100)

def finalize_result(score):

    score = round(max(0, min(score, 100)))

    if score >= 90:
        status = "Excellent"
        severity = "Very Low"

    elif score >= 75:
        status = "Good"
        severity = "Low"

    elif score >= 55:
        status = "Needs Correction"
        severity = "Moderate"

    else:
        status = "Poor"
        severity = "High"

    return score, status, severity

def score_standing(angles):

    score = 100
    issues = []

    left = angles.get("left_knee")
    right = angles.get("right_knee")
    spine = angles.get("spine")

    shoulder = None

    if (
        angles.get("shoulder") is not None and
        angles.get("right_shoulder") is not None
    ):
        shoulder = (
            angles["shoulder"] +
            angles["right_shoulder"]
        ) / 2

    ex = EXERCISES["standing"]

    # ----------------------------
    # Left Knee
    # ----------------------------

    if left is not None:

        if left < 160:
            score -= 8
            issues.append("Left knee slightly bent")

    # ----------------------------
    # Right Knee
    # ----------------------------

    if right is not None:

        if right < ex["knee_min"]:
            score -= 8
            issues.append("Right knee slightly bent")

    # ----------------------------
    # Spine
    # ----------------------------

    if spine is not None:

        if spine < ex["spine_min"]:
            score -= 20
            issues.append("Stand more upright")

    # ----------------------------
    # Shoulder
    # ----------------------------

    if shoulder is not None:

        if shoulder <  165:

            score -= 12

            issues.append("Keep shoulders aligned")

    knee_asym = angles.get("knee_asymmetry")

    if (
        knee_asym is not None and
        knee_asym > ASYMMETRY_THRESHOLD
    ):

        score -= 10

        issues.append(
            f"Knee asymmetry ({knee_asym:.1f}°)"
        )
    
    score = max(0,min(score,100))

    return score, issues

def score_squat(angles):

    score = 100
    issues = []

    ex = EXERCISES["squat"]

    spine = angles.get("spine")

    knees = []

    if angles.get("left_knee") is not None:
        knees.append(angles["left_knee"])

    if angles.get("right_knee") is not None:
        knees.append(angles["right_knee"])

    # --------------------------------------------------
    # Knee Evaluation
    # --------------------------------------------------

    if len(knees) == 0:

        issues.append("No knees detected")

        score -= 20

    else:

        knee = min(knees)

        ideal = 95

        error = abs(knee - ideal)

        score -= min(error * 0.5, 30)

        if error > 15:

            issues.append(
                "Front knee should be closer to 90°"
            )

    # --------------------------------------------------
    # Spine
    # --------------------------------------------------

    if spine is not None:

        if spine < ex["spine_min"]:

            score -= (ex["spine_min"] - spine) * 0.35

            issues.append(
                "Keep your back slightly straighter"
            )
    score = max(0,min(score,100))

    return score, issues

def score_lunge(angles):

    score = 100
    issues = []

    spine = angles.get("spine")
    left = angles.get("left_knee")
    right = angles.get("right_knee")

    knees = []

    if left is not None:
        knees.append(left)

    if right is not None:
        knees.append(right)

    if len(knees) < 2:

        score -= 10
        issues.append("One leg is not fully visible")

    else:

        front = min(knees)
        back = max(knees)

        # Front Knee
        error = abs(front - 90)

        if error > 10:
            score -= min(error * 0.6, 25)
            issues.append("Front knee should be close to 90°")

        # Back Knee
        if back < 165:
            score -= min((165 - back) * 0.5, 20)
            issues.append("Keep the back leg straighter")

    # Spine
    if spine is not None:

        if spine < 150:

            score -= (150 - spine) * 0.5
            issues.append("Keep your torso upright")

    score = max(0,min(score,100))
    return score, issues

def score_warrior(angles):

    score = 100
    issues = []

    spine = angles.get("spine")
    shoulder = angles.get("shoulder")
    right_shoulder = angles.get("right_shoulder")

    knees = []

    if angles.get("left_knee") is not None:
        knees.append(angles["left_knee"])

    if angles.get("right_knee") is not None:
        knees.append(angles["right_knee"])

    if len(knees) >= 2:

        front = min(knees)
        back = max(knees)

        if abs(front - 90) > 12:
            score -= 20
            issues.append("Front knee should stay near 90°")

        if back < 165:
            score -= 15
            issues.append("Back leg should remain straight")

    if spine is not None:

        if spine < 100:

            score -= 15
            issues.append("Avoid leaning too much")

    if shoulder is not None and right_shoulder is not None:

        asym = abs(shoulder - right_shoulder)

        if asym > 12:

            score -= 10
            issues.append("Keep both arms level")

    score = max(0,min(score,100))
    return score, issues

def score_bridge(angles):

    score = 100
    issues = []

    spine = angles.get("spine")

    knees = []

    if angles.get("left_knee") is not None:
        knees.append(angles["left_knee"])

    if angles.get("right_knee") is not None:
        knees.append(angles["right_knee"])

    if len(knees) > 0:

        knee = sum(knees) / len(knees)

        if knee < 80 or knee > 110:

            score -=10
            issues.append("Keep knees around 90°")

    if spine is not None:

        if spine < 155:

            score -= 25
            issues.append("Raise your hips higher")
    score = max(0,min(score,100))
    return score, issues

def score_shoulder_raise(angles):

    score = 100
    issues = []

    left = angles.get("shoulder")
    right = angles.get("right_shoulder")

    if left is None or right is None:

        score -= 25
        issues.append("Both shoulders should be visible")

    else:

        average = (left + right) / 2

        if average < 160:

            score -= 20

            issues.append("Raise your arms higher")

        elif average > 178:

            score -= 8

            issues.append("Avoid overextending your shoulders")

        asym = abs(left - right)

        if asym > 10:

            score -= 10
            issues.append("Raise both arms evenly")

    score = max(0,min(score,100))
    return score, issues

def analyze_posture(angles, exercise=DEFAULT_EXERCISE):

    exercise = exercise.lower()

    # ----------------------------
    # Exercise Selection
    # ----------------------------

    if exercise == "standing":

        score, issues = score_standing(angles)

    elif exercise == "squat":

        score, issues = score_squat(angles)

    elif exercise == "lunge":

        score, issues = score_lunge(angles)

    elif exercise == "bridge":

        score, issues = score_bridge(angles)

    elif exercise == "warrior":

        score, issues = score_warrior(angles)

    elif exercise == "shoulder_raise":

        score, issues = score_shoulder_raise(angles)

    else:

        score, issues = score_standing(angles)

    # ----------------------------
    # Clamp Score
    # ----------------------------

    score, status, severity = finalize_result(score)

    # ----------------------------
    # Confidence
    # ----------------------------

    confidence = calculate_confidence(angles)

    # ----------------------------
    # Final Output
    # ----------------------------

    return {

        "status": status,

        "score": score,

        "severity": severity,

        "confidence": confidence,

        "issues": issues,

        "exercise": exercise,

    }