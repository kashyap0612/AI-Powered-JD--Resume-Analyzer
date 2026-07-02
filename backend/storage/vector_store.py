from pathlib import Path

import faiss
import numpy as np

BASE_STORAGE = Path(__file__).resolve().parents[2] / "storage"
EMBED_DIR = BASE_STORAGE / "embeddings"
INDEX_PATH = EMBED_DIR / "jd.index"
META_PATH = EMBED_DIR / "jd_index_meta.npy"


def _load_index() -> faiss.IndexFlatIP:
    EMBED_DIR.mkdir(parents=True, exist_ok=True)
    if INDEX_PATH.exists():
        return faiss.read_index(str(INDEX_PATH))
    return faiss.IndexFlatIP(384)


def upsert_jd_vector(jd_document_id: str, jd_index: int, vector: np.ndarray) -> None:
    index = _load_index()
    vector = np.array([vector], dtype="float32")
    index.add(vector)
    faiss.write_index(index, str(INDEX_PATH))

    entry = np.array([[jd_document_id, str(jd_index)]], dtype=object)
    if META_PATH.exists():
        old = np.load(META_PATH, allow_pickle=True)
        entry = np.concatenate([old, entry], axis=0)
    np.save(META_PATH, entry, allow_pickle=True)
