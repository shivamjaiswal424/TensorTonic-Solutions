import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    P=math.comb(n,k)*(p**k)*((1-p)**(n-k))
    sum=0
    for i in range(k+1):
        value=math.comb(n,i)*(p**i)*((1-p)**(n-i))
        sum+=value
    
    return {"pmf":P,"cdf":sum}