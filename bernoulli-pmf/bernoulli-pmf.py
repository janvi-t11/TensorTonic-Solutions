import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    arr = np.asarray(x, dtype=np.float64)
    pmf = np.where(arr == 1, p, np.where(arr == 0, 1.0 - p, 0.0))
    mean = float(p)
    variance= float(p*(1.0-p)) 
    
    return{
        "pmf":pmf,
        "mean": mean,
        "variance":variance   
    }
    
    pass