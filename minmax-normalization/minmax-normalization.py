import numpy as np

def minmax_scale(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns a floating-point NumPy array matching the shape of X.
    """
    # Write code here
    X=np.asarray(X,dtype=float)
    x_min=np.min(X,axis=axis,keepdims=True)
    x_max=np.max(X,axis=axis,keepdims=True)

    data_range=x_max-x_min
    valid=data_range>eps
    denom=np.where(valid,data_range,1.0)

    scaled=(X-x_min)/denom

    return np.where(valid,scaled,0.0)