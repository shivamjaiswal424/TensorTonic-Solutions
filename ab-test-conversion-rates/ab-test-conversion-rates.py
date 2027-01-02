import math
from statistics import NormalDist

def ab_test_conversion(control_conversions: int, control_n: int, treatment_conversions: int, treatment_n: int, alpha: float = 0.05) -> dict:
    nd = NormalDist()                      # mean 0, std 1
    p_c = control_conversions / control_n
    p_t = treatment_conversions / treatment_n
    lift = p_t - p_c

    # Test: pooled
    pooled = (control_conversions + treatment_conversions) / (control_n + treatment_n)
    se_pooled = math.sqrt(pooled * (1 - pooled) * (1 / control_n + 1 / treatment_n))
    if se_pooled == 0:
        z, p_value = 0.0, 1.0
    else:
        z = lift / se_pooled
        p_value = 2 * nd.cdf(-abs(z))

    # Interval: unpooled
    se_unpooled = math.sqrt(p_c * (1 - p_c) / control_n + p_t * (1 - p_t) / treatment_n)
    z_crit = -nd.inv_cdf(alpha / 2)        # about 1.96 when alpha = 0.05
    margin = z_crit * se_unpooled

    return {"lift": lift, "z": z, "p_value": p_value,
            "ci_low": lift - margin, "ci_high": lift + margin, "significant": p_value < alpha}