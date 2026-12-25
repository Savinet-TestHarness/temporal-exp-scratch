"""Number helpers. Every public function here must be documented in API.md."""


def clamp(x, lo, hi):
    """Return x limited to the closed range [lo, hi].

    Raises ValueError if lo > hi.
    """
    if lo > hi:
        raise ValueError("lo must be less than or equal to hi")
    return max(lo, min(hi, x))


def mean(values):
    """Arithmetic mean of a non-empty sequence."""
    values = list(values)
    if not values:
        raise ValueError("mean of empty sequence")
    return sum(values) / len(values)
