"""Number helpers. Every public function here must be documented in API.md."""


def mean(values):
    """Arithmetic mean of a non-empty sequence."""
    values = list(values)
    if not values:
        raise ValueError("mean of empty sequence")
    return sum(values) / len(values)


def lerp(a, b, t):
    """Linear interpolation between a and b by factor t."""
    return a + (b - a) * t


def clamp(x, lo, hi):
    """Return x limited to the closed range [lo, hi]."""
    if lo > hi:
        raise ValueError(f"lo ({lo}) must not be greater than hi ({hi})")
    return max(lo, min(x, hi))
