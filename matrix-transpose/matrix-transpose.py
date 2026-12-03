import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    A = np.array(A)                 # list -> array (makes a copy, original untouched)
    N, M = A.shape                  # N rows, M columns

    result = np.empty((M, N), dtype=A.dtype)   # new array with swapped shape

    for j in range(M):
        result[j] = A[:, j]         # row j of result = column j of A

    return result