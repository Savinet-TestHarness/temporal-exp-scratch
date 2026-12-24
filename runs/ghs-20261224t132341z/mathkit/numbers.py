"""Number helpers. Every public function here must be documented in API.md."""


def mean(values):
    """Arithmetic mean of a non-empty sequence."""
    values = list(values)
    if not values:
        raise ValueError("mean of empty sequence")
    return sum(values) / len(values)


def clamp(x, lo, hi):
    """Return x limited to the closed range [lo, hi]."""
    if lo > hi:
        raise ValueError("lo must be <= hi")
    return max(lo, min(x, hi))


def lerp(a, b, t):
    """Linear interpolation between a and b at parameter t."""
    return a + (b - a) * t
