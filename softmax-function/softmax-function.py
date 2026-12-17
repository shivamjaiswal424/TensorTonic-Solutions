import numpy as np

def softmax(x: list) -> np.ndarray:
    """
    Returns stable softmax probabilities as a NumPy array matching the shape of x.
    """
    # Write code here
    x=np.array(x,dtype=float)
    m=np.max(x,axis=-1,keepdims=True)
    
    e=np.exp(x-m)
    return e/np.sum(e,axis=-1,keepdims=True)
    