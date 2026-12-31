import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    # Write code here

    X=np.asarray(X,dtype=float)
    N=X.shape[0]
    
    mean=X.mean(axis=0)
    Z=X-mean

    cov=(Z.T@Z)/(N-1)

    sigma=np.sqrt(np.diag(cov))

    denom=np.outer(sigma,sigma)

    return cov/denom
    