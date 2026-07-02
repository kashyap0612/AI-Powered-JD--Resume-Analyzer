import numpy as np


def cosine_similarity_score(vec_a: np.ndarray, vec_b: np.ndarray) -> float:
    denom = float(np.linalg.norm(vec_a) * np.linalg.norm(vec_b))
    if denom == 0:
        return 0.0
    score = float(np.dot(vec_a, vec_b) / denom)
    return max(0.0, min(1.0, score))
