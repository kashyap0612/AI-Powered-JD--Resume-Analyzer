import numpy as np
from sentence_transformers import SentenceTransformer

_model = SentenceTransformer("all-MiniLM-L6-v2")


def embed_text(text: str) -> np.ndarray:
    vector = _model.encode([text], normalize_embeddings=True)[0]
    return np.array(vector, dtype="float32")
