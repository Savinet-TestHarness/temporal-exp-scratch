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
    return max(lo, min(x, hi))


def sign(x):
    """Return the sign of a number: -1, 0, or 1."""
    if x < 0:
        return -1
    elif x > 0:
        return 1
    else:
        return 0
