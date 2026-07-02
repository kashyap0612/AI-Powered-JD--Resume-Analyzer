import json
import os
from typing import Any

import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

def _get_model():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return None
    genai.configure(api_key=api_key)
    return genai.GenerativeModel("gemini-2.5-flash")


def _safe_json_parse(text: str, fallback: Any):
    cleaned = text.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        return fallback


def structure_jd_with_gemini(jd_text: str) -> list[dict]:
    model = _get_model()
    if model is None:
        return [
            {
                "company": "Unknown",
                "role": "Unknown Role",
                "skills": [],
                "responsibilities": [],
                "requirements": [],
                "location": "Unknown",
                "experience": "Unknown",
            }
        ]

    prompt = (
        "Extract all job descriptions from this document. "
        "Return JSON array. Each object must contain: "
        "company, role, skills, responsibilities, requirements, location, experience.\n\n"
        f"Document:\n{jd_text}"
    )
    resp = model.generate_content(prompt)
    parsed = _safe_json_parse(resp.text, [])
    return parsed if isinstance(parsed, list) else []


def evaluate_resume_with_gemini(
    resume_text: str,
    selected_jd_json: dict,
    skill_gap: list[str],
) -> dict:
    model = _get_model()
    fallback = {
        "score": "3.00",
        "improvements": [
            "Add measurable project outcomes.",
            "Highlight relevant domain tools clearly.",
            "Quantify impact in recent experience.",
        ],
    }
    if model is None:
        return fallback

    prompt = (
        "Evaluate resume fit for selected JD.\n"
        "Return JSON: {\"score\":\"x.xx\",\"improvements\":[...]}\n"
        "Rules: Score max 5, exactly 3 improvements, each <= 10 words, moderately formal wording.\n\n"
        f"Resume Text:\n{resume_text}\n\n"
        f"Selected JD JSON:\n{json.dumps(selected_jd_json)}\n\n"
        f"Skill Gap:\n{json.dumps(skill_gap)}"
    )
    resp = model.generate_content(prompt)
    parsed = _safe_json_parse(resp.text, fallback)
    if not isinstance(parsed, dict):
        return fallback

    improvements = parsed.get("improvements", fallback["improvements"])
    if not isinstance(improvements, list) or len(improvements) != 3:
        improvements = fallback["improvements"]

    score = str(parsed.get("score", fallback["score"]))
    return {"score": score, "improvements": improvements}
