from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile

BASE_STORAGE = Path(__file__).resolve().parents[2] / "storage"
RAW_FILES_DIR = BASE_STORAGE / "raw_files"


def _ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


async def save_upload_file(file: UploadFile, prefix: str) -> tuple[str, Path]:
    _ensure_dir(RAW_FILES_DIR)
    suffix = Path(file.filename or "").suffix.lower()
    file_id = f"{prefix}_{uuid4().hex}"
    file_path = RAW_FILES_DIR / f"{file_id}{suffix}"

    content = await file.read()
    file_path.write_bytes(content)
    return file_id, file_path


def resolve_raw_file(file_id: str) -> Path | None:
    _ensure_dir(RAW_FILES_DIR)
    for item in RAW_FILES_DIR.glob(f"{file_id}.*"):
        return item
    return None
