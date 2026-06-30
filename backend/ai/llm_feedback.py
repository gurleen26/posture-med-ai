from groq import Groq


def get_ai_feedback(angles: dict, exercise: str, analysis: dict) -> str:
    """
    Generates AI-powered physiotherapy feedback using
    Groq Llama 3.3.
    """

    try:

        client = Groq()

        score = analysis.get("score", "N/A")
        status = analysis.get("status", "Unknown")
        severity = analysis.get("severity", "Unknown")
        confidence = analysis.get("confidence", "N/A")

        issues = analysis.get("issues", [])

        issues_text = (
            "\n".join(f"• {issue}" for issue in issues)
            if issues
            else "• No posture issues detected."
        )

        prompt = f"""
You are a senior physiotherapist reviewing the output of a Computer Vision posture analysis system.

The joint angles, posture score, confidence and detected issues have ALREADY been calculated.

IMPORTANT RULES

• Never invent new measurements.
• Never calculate new joint angles.
• Never diagnose diseases.
• Never prescribe medicine.
• Never contradict the provided score.
• Base every statement ONLY on the provided measurements.

====================================================================

EXERCISE

{exercise.title()}

====================================================================

COMPUTER VISION RESULTS

Overall Score:
{score}/100

Status:
{status}

Severity:
{severity}

Detection Confidence:
{confidence}%

====================================================================

MEASURED JOINTS

Front (Bent) Knee:
{min(angles.get("left_knee",999), angles.get("right_knee",999)) if angles.get("left_knee") is not None and angles.get("right_knee") is not None else "N/A"}°
Ideal: 90°–100°

Back (Straight) Knee:
{max(angles.get("left_knee",-1), angles.get("right_knee",-1)) if angles.get("left_knee") is not None and angles.get("right_knee") is not None else "N/A"}°
Ideal: 170°–180°

Spine:
{angles.get("spine","N/A")}°
Ideal: 170°–180°

Shoulder Alignment:
{angles.get("shoulder","N/A")}°
Ideal: 170°–180°

====================================================================

RULE-BASED ISSUES

{issues_text}

====================================================================

YOUR TASK

Write a professional physiotherapy report.

Whenever an angle is inside the ideal range,
mention it as a strength.

Whenever an angle is outside the ideal range,
explain exactly how the patient should improve.

Do NOT repeat the same information.

Avoid generic advice.

Mention actual angle values whenever possible.

Keep the tone professional and encouraging.

====================================================================

RETURN EXACTLY THIS FORMAT

Clinical Summary
(2-3 sentences)

------------------------------------------------

Measured Joint Analysis

• Front Knee: explain using its measured angle.
• Back Knee: explain using its measured angle.
• Spine: explain using its measured angle.
• Shoulders: explain using its measured angle.

------------------------------------------------

Strengths

• Bullet
• Bullet

------------------------------------------------

Areas for Improvement

• Bullet(s)

If there are no issues write:

No significant posture deviations detected.

------------------------------------------------

Recommended Corrections

• Bullet
• Bullet
• Bullet

------------------------------------------------

Safety Advice

One short sentence.

------------------------------------------------

Overall Interpretation

One sentence explaining what a score of {score}/100 means.

Maximum length: 220 words.
"""

        response = client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            temperature=0.3,

            max_tokens=180,

            messages=[

                {
                    "role": "system",
                    "content": (
                        "You are a senior physiotherapist who reviews Computer Vision posture analyses. "
                        "The measurements are already computed by the vision model. "
                        "Never invent measurements or diagnoses. "
                        "Use the provided score, confidence and joint angles to generate a structured "
                        "clinical report that is easy for patients to understand."
                    ),
                },

                {
                    "role": "user",
                    "content": prompt,
                },

            ],
        )

        return response.choices[0].message.content.strip()

    except Exception as e:

        print("Groq API Error:", e)

        return (
            "Overall Assessment:\n"
            "AI feedback is temporarily unavailable.\n\n"
            "Posture Corrections:\n"
            "• Review the detected posture issues.\n"
            "• Correct your alignment before continuing.\n\n"
            "Safety Advice:\n"
            "Stop the exercise if you experience pain.\n\n"
            "Encouragement:\n"
            "Keep practicing with proper form."
        )