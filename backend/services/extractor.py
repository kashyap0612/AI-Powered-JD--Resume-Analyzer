from pathlib import Path

import fitz
import trafilatura
from docx import Document
from PIL import Image
import pytesseract


def _extract_pdf(path: Path) -> str:
    doc = fitz.open(path)
    text = "\n".join(page.get_text() for page in doc)
    doc.close()
    return text


def _extract_docx(path: Path) -> str:
    doc = Document(path)
    return "\n".join(p.text for p in doc.paragraphs)


def _extract_txt(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def _extract_image(path: Path) -> str:
    img = Image.open(path)
    return pytesseract.image_to_string(img)


def _extract_url(path: Path) -> str:
    url = path.read_text(encoding="utf-8", errors="ignore").strip()
    downloaded = trafilatura.fetch_url(url)
    return trafilatura.extract(downloaded) or ""


def extract_text_from_file(file_path: Path) -> str:
    ext = file_path.suffix.lower()
    if ext == ".pdf":
        return _extract_pdf(file_path)
    if ext == ".docx":
        return _extract_docx(file_path)
    if ext == ".txt":
        return _extract_txt(file_path)
    if ext in {".png", ".jpg", ".jpeg", ".bmp", ".tiff"}:
        return _extract_image(file_path)
    if ext in {".url", ".webloc"}:
        return _extract_url(file_path)
    raise ValueError(f"Unsupported file format: {ext}")
