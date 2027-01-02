import numpy as np
import math

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """
    # Write code here
    x_mean=np.mean(x)
    n=len(x)
    s=0;
    sum=0
    for i in range (n):
        value=(x[i]-x_mean)**2
        value=value/(n-1)
        sum+=value
    s=math.sqrt(sum)
    t=0
    if s==0:
        return float('inf')
    elif x_mean==mu0:
        t=0
    else:
        t=(x_mean-mu0)/(s/np.sqrt(n))
    return float(t)