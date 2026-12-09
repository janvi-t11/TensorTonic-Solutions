import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    X = np.asarray(X, dtype=float)
    N = X.shape[0]
    xc = X - np.mean(X, axis=0)
    return (xc.T @ xc) / (N - 1)