"""Number helpers. Every public function here must be documented in API.md."""

from math import sqrt


def mean(values):
    """Arithmetic mean of a non-empty sequence."""
    values = list(values)
    if not values:
        raise ValueError("mean of empty sequence")
    return sum(values) / len(values)


def lerp(a, b, t):
    """Linear interpolation between a and b by factor t."""
    return a + (b - a) * t


def variance(values):
    """Population variance of a non-empty sequence."""
    values = list(values)
    if not values:
        raise ValueError("variance of empty sequence")
    m = mean(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def stdev(values):
    """Population standard deviation of a non-empty sequence."""
    return sqrt(variance(values))
