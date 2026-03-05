from datetime import datetime
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter
from pydantic import BaseModel, Field

from storage.metadata_store import write_json

router = APIRouter()


class FeedbackRequest(BaseModel):
    jd_id: str
    resume_id: str
    rating: int = Field(ge=1, le=5)
    comment: str = ""
    timestamp: str | None = None


@router.post("/feedback")
def save_feedback(payload: FeedbackRequest) -> dict:
    feedback_id = f"fb_{uuid4().hex}"
    ts = payload.timestamp or datetime.utcnow().isoformat()
    data = {
        "feedback_id": feedback_id,
        "jd_id": payload.jd_id,
        "resume_id": payload.resume_id,
        "rating": payload.rating,
        "comment": payload.comment,
        "timestamp": ts,
    }
    out_path = Path(__file__).resolve().parents[2] / "storage" / "feedback" / f"{feedback_id}.json"
    write_json(out_path, data)
    return {"status": "saved", "feedback_id": feedback_id}
