import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
    # Write code here
    X=np.asarray(X,dtype=float)
    mu=np.mean(X,axis=axis,keepdims=True)
    sig=np.std(X,axis=axis,keepdims=True)
    safe_sig=np.where(sig>eps,sig,1.0)

    Z=(X-mu)/safe_sig
    return np.where(sig>eps,Z,0.0)
    