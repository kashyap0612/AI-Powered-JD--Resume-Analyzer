from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile

from services.extractor import extract_text_from_file
from services.gemini_client import structure_jd_with_gemini
from storage.file_store import save_upload_file
from storage.metadata_store import write_json

router = APIRouter()


@router.post("/upload")
async def upload_files(
    resume: UploadFile = File(..., description="Resume PDF"),
    job_description_file: UploadFile = File(..., description="JD document"),
) -> dict:
    if not resume.filename or Path(resume.filename).suffix.lower() != ".pdf":
        raise HTTPException(status_code=400, detail="resume must be a PDF")

    resume_id, resume_path = await save_upload_file(resume, prefix="resume")
    jd_id, jd_path = await save_upload_file(job_description_file, prefix="jd")

    jd_text = extract_text_from_file(jd_path)
    if not jd_text.strip():
        raise HTTPException(status_code=400, detail="Failed to extract text from JD file")

    jd_items = structure_jd_with_gemini(jd_text)
    write_json(Path("../storage/jd_json") / f"{jd_id}.json", jd_items)

    return {
        "resume_id": resume_id,
        "jd_document_id": jd_id,
        "resume_path": str(resume_path),
        "jd_path": str(jd_path),
        "extracted_jds": jd_items,
    }
