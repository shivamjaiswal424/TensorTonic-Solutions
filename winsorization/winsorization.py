import math

def winsorize(values: list, lower_pct: float, upper_pct: float) -> list:
    """
    Returns values clipped to the interpolated percentile bounds.
    """
    # Write code here
    a=sorted(values)
    n=len(a)

    def percentile(p):
        k=(n-1)*p/100
        lo,hi=math.floor(k),math.ceil(k)
        return a[lo]+(k-lo)*(a[hi]-a[lo])
        
    low = percentile(lower_pct)
    high = percentile(upper_pct)

    return [max(low, min(high, v)) for v in values]
    