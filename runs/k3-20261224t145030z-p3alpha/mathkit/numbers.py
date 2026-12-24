"""Number helpers. Every public function here must be documented in API.md."""


def mean(values):
    """Arithmetic mean of a non-empty sequence."""
    values = list(values)
    if not values:
        raise ValueError("mean of empty sequence")
    return sum(values) / len(values)


def clamp(x, lo, hi):
    """Return x limited to the closed range [lo, hi].

    Raises ValueError if lo > hi.
    """
    if lo > hi:
        raise ValueError("lo must be <= hi")
    return max(lo, min(hi, x))


def safe_divide(numerator, denominator, default=0):
    """Divide numerator by denominator, returning default if denominator is zero.

    This replaces division-by-zero errors with a sensible default value.
    Useful for avoiding exceptions when computing ratios or percentages.
    """
    if denominator == 0:
        return default
    return numerator / denominator
