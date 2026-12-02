import numpy as np

def cosine_similarity(a, b):
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    y = np.dot(a, b)

    a1 = np.linalg.norm(a)
    b1 = np.linalg.norm(b)

    if a1 == 0 or b1 == 0:
        return 0.0

    return float(y / (a1 * b1))
