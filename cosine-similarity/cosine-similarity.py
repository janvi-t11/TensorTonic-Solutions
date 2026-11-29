import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    return 0.0 if (d := np.linalg.norm(a := np.asarray(a, dtype=float)) * np.linalg.norm(b := np.asarray(b, dtype=float))) == 0 else float((a @ b) / d)
    pass