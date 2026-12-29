import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    n=len(x)
    x=np.asarray(x,dtype=float)
    mean=np.mean(x)
    variance=np.sum((x-mean)**2)/(n-1)
    std=np.sqrt(variance)
    return {
        "variance":variance,
        "standard_deviation":std
    }