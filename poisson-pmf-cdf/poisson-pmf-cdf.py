import math

def poisson_pmf_cdf(lam: float, k: int) -> dict:

    pmf=0
    cdf=0
    fact=1
    for i in range(k+1):
        if i==0:
            fact=fact
        else:
            fact=fact*i

        
        value=(math.exp(-lam)*(lam**i))/fact
        cdf+=value
        if i==k:
            pmf=value

    return {"pmf":pmf,"cdf":cdf}