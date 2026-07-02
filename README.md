# resume-jd-matcher

Full-stack Resume–Job Description Matching application.

## Features
- Upload resume (`PDF`) and JD file (`PDF`, `DOCX`, `TXT`, image, URL-file).
- Raw upload persistence in `storage/raw_files/`.
- JD extraction + Gemini structuring into JSON.
- Resume skill parsing from `Skills` section.
- Deterministic skill normalization, matched/missing skills, and skill gap.
- SentenceTransformer embeddings (`all-MiniLM-L6-v2`) and cosine similarity.
- Gemini-based scoring + 3 suggestions.
- Final score + confidence label.
- User feedback storage.

## Prerequisites
- Python 3.11+
- Node.js 18+
- (Optional) `GEMINI_API_KEY` for live Gemini responses
- (Optional for image OCR) Tesseract installed on host

## Run Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export GEMINI_API_KEY=your_key_here  # optional
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Run Frontend
```bash
cd frontend
npm install
npm run dev
```

Frontend runs at `http://localhost:5173`, backend at `http://localhost:8000`.

## API Endpoints
- `POST /upload` – upload resume and JD file, returns extracted JD list.
- `POST /evaluate` – evaluate selected JD using deterministic + AI pipeline.
- `POST /feedback` – save user feedback JSON.
- `GET /health` – health check.

## Storage Layout
- `storage/raw_files/` uploaded source files
- `storage/jd_json/` structured JD JSON from Gemini
- `storage/embeddings/` FAISS index and index metadata
- `storage/metadata/` reserved metadata folder
- `storage/feedback/` user feedback entries
