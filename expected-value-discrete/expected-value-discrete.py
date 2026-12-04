import numpy as np

def expected_value_discrete(x, p):
    x = np.asarray(x, dtype= np.float64)
    p = np.asarray(p, dtype = np.float64)
    return float(np.sum(x*p))
    
