from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    arr = np.array(x, dtype=float)

    mean = float(np.mean(arr))
    median = float(np.median(arr))

    counts = Counter(x)
    highest = max(counts.values())
    mode = float(min(v for v, c in counts.items() if c == highest))

    return {"mean": mean, "median": median, "mode": mode}