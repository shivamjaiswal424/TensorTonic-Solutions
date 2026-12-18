import math

def log_transform(values: list) -> list:
    """
    Returns the log1p-transformed values. Rounding to four decimals is optional.
    """
    # Write code here
    
    for i in range(len(values)):
        values[i]=math.log1p(values[i])
    return values
    