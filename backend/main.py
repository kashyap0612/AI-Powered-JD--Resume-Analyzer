from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

print("working")

from api.upload import router as upload_router
from api.evaluate import router as evaluate_router
from api.feedback import router as feedback_router

app = FastAPI(title="Resume JD Matcher API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload_router, tags=["upload"])
app.include_router(evaluate_router, tags=["evaluate"])
app.include_router(feedback_router, tags=["feedback"])


@app.get("/health")
def health_check() -> dict:
    return {"status": "ok"}
