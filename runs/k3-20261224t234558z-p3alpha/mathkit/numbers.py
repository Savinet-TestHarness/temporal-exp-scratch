"""Number helpers. Every public function here must be documented in API.md."""


def mean(values):
    """Arithmetic mean of a non-empty sequence."""
    values = list(values)
    if not values:
        raise ValueError("mean of empty sequence")
    return sum(values) / len(values)


def clamp(x, lo, hi):
    """Return x limited to the closed range [lo, hi]; raise ValueError if lo > hi."""
    if lo > hi:
        raise ValueError("lo > hi")
    if x < lo:
        return lo
    if x > hi:
        return hi
    return x
