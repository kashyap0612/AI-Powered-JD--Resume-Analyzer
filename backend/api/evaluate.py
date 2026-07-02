from pathlib import Path

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from services.embeddings import embed_text
from services.explanation_engine import explain_skill_alignment
from services.gemini_client import evaluate_resume_with_gemini
from services.resume_parser import parse_resume_pdf
from services.similarity import cosine_similarity_score
from services.skill_gap import calculate_skill_gap
from services.skill_normalizer import normalize_skills
from storage.file_store import resolve_raw_file
from storage.metadata_store import read_json
from storage.vector_store import upsert_jd_vector

router = APIRouter()


class EvaluateRequest(BaseModel):
    resume_id: str
    jd_document_id: str
    jd_index: int = Field(ge=0)


@router.post("/evaluate")
def evaluate(request: EvaluateRequest) -> dict:
    resume_path = resolve_raw_file(request.resume_id)
    if not resume_path:
        raise HTTPException(status_code=404, detail="resume not found")

    jd_json_path = Path(__file__).resolve().parents[2] / "storage" / "jd_json" / f"{request.jd_document_id}.json"
    if not jd_json_path.exists():
        raise HTTPException(status_code=404, detail="JD JSON not found")

    jd_items = read_json(jd_json_path)
    if request.jd_index >= len(jd_items):
        raise HTTPException(status_code=400, detail="Invalid jd_index")

    selected_jd = jd_items[request.jd_index]

    resume_text, resume_skills = parse_resume_pdf(resume_path)
    jd_skills = selected_jd.get("skills", [])
    jd_text = "\n".join(
        [
            selected_jd.get("company", ""),
            selected_jd.get("role", ""),
            " ".join(jd_skills),
            " ".join(selected_jd.get("responsibilities", [])),
            " ".join(selected_jd.get("requirements", [])),
        ]
    )

    normalized_resume_skills = normalize_skills(resume_skills)
    normalized_jd_skills = normalize_skills(jd_skills)

    missing_skills = calculate_skill_gap(normalized_jd_skills, normalized_resume_skills)
    explanation = explain_skill_alignment(normalized_jd_skills, normalized_resume_skills)

    resume_vec = embed_text(resume_text)
    jd_vec = embed_text(jd_text)
    upsert_jd_vector(request.jd_document_id, request.jd_index, jd_vec)

    cosine_similarity = cosine_similarity_score(resume_vec, jd_vec)
    cosine_scaled = cosine_similarity * 5

    gemini_result = evaluate_resume_with_gemini(
        resume_text=resume_text,
        selected_jd_json=selected_jd,
        skill_gap=missing_skills,
    )

    gemini_score = min(float(gemini_result["score"]), 5.0)
    final_score = (cosine_scaled + gemini_score) / 2

    if final_score >= 4.2:
        confidence = "Strong Match"
    elif final_score >= 3.2:
        confidence = "Moderate Match"
    else:
        confidence = "Weak Match"

    return {
        "cosine_similarity": round(cosine_similarity, 4),
        "gemini_score": round(gemini_score, 2),
        "final_score": round(final_score, 2),
        "confidence": confidence,
        "matched_skills": explanation["matched_skills"],
        "missing_skills": explanation["missing_skills"],
        "improvements": gemini_result["improvements"],
    }
