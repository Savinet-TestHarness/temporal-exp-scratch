def to_sqft(m2, digits=None):
    """Convert square metres to square feet.

    Args:
        m2: area in square metres.
        digits: optional number of decimal places to round to.

    Returns:
        area in square feet, optionally rounded.
    """
    result = m2 * 10.7639104
    if digits is not None:
        return round(result, digits)
    return result
