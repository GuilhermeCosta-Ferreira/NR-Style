# ================================================================
# 1. Section: Functions
# ================================================================
def p_to_stars(p: float) -> str:
    """Turn a p-value into the label drawn above a comparison.

    Gives `***` below 0.001, `**` below 0.01, `*` below 0.05 and `ns` otherwise.
    A NaN p-value, which a test returns when it cannot be computed, also gives
    `ns`.

    Examples:
        >>> p_to_stars(0.004)
        '**'
    """
    if p < 0.001:
        return "***"
    if p < 0.01:
        return "**"
    if p < 0.05:
        return "*"
    return "ns"
