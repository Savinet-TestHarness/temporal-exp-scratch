"""Number helpers. Every public function here must be documented in API.md."""

import math


def mean(values):
    """Arithmetic mean of a non-empty sequence."""
    values = list(values)
    if not values:
        raise ValueError("mean of empty sequence")
    return sum(values) / len(values)


def stdev(values):
    """Population standard deviation of a non-empty sequence."""
    values = list(values)
    if not values:
        raise ValueError("stdev of empty sequence")
    m = mean(values)
    variance = sum((x - m) ** 2 for x in values) / len(values)
    return math.sqrt(variance)
