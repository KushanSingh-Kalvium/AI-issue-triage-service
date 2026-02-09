import numpy as np

SIMILARITY_THRESHOLD = 0.8

def cosine_similarity(a: list[float], b: list[float]) -> float:
    return float(np.dot(a, b))

def find_duplicates(
    target_embedding: list[float],
    existing: list[tuple[int, list[float]]],
) -> list[int]:
    duplicates = []

    for issue_id, embedding in existing:
        score = cosine_similarity(target_embedding, embedding)
        if score >= SIMILARITY_THRESHOLD:
            duplicates.append(issue_id)

    return duplicates
