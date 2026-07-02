from pathlib import Path

import fitz

from services.skill_normalizer import normalize_skills


def _extract_pdf_text(path: Path) -> str:
    doc = fitz.open(path)
    text = "\n".join(page.get_text() for page in doc)
    doc.close()
    return text


def _extract_skills_section(text: str) -> list[str]:
    lines = text.splitlines()
    collecting = False
    skill_lines: list[str] = []

    for line in lines:
        clean = line.strip()
        low = clean.lower()
        if low.startswith("skills"):
            collecting = True
            if ":" in clean:
                skill_lines.append(clean.split(":", 1)[1])
            continue

        if collecting:
            if not clean:
                break
            if any(low.startswith(h) for h in ["experience", "education", "projects", "summary"]):
                break
            skill_lines.append(clean)

    merged = "\n".join(skill_lines)
    raw_skills = [s.strip() for part in merged.split("\n") for s in part.split(",") if s.strip()]
    return normalize_skills(raw_skills)


def parse_resume_pdf(path: Path) -> tuple[str, list[str]]:
    text = _extract_pdf_text(path)
    skills = _extract_skills_section(text)
    return text, skills
