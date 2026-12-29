from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    x=np.asarray(x,dtype=float)
    mean=np.mean(x)
    mediam=np.median(x)
    counts=Counter(x.tolist())
    max_freq=max(counts.values())

    mode=min(val for val,freq in counts.items() if freq==max_freq)
    
    return {
        "mean":float(np.mean(x)),
        "median":float(np.median(x)),
        "mode":float(mode)
    }
    