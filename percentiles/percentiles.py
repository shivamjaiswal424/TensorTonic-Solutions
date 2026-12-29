import numpy as np

def percentiles(x: list, q: list) -> np.ndarray:
    """
    Returns a NumPy array of percentiles.
    """
    # Write code here
    n=len(x)
    x=np.sort(np.asarray(x,dtype=float))
    q=np.asarray(q,dtype=float)
    
    pos=q*(n-1)/100
    lo=np.floor(pos).astype(int)
    hi=np.ceil(pos).astype(int)
    frac=pos-lo

    return x[lo]+frac*(x[hi]-x[lo])
    