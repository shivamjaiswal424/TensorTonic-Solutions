import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    list=[]
    for i in x:
        if i==0:
            list.append(1-p)
        else:
            list.append(p)
            
    variance=p*(1-p)

    return {"pmf":list,"mean":p,"variance":variance}