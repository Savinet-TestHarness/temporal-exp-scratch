"""Number helpers. Every public function here must be documented in API.md."""

import math


def mean(values):
    """Arithmetic mean of a non-empty sequence."""
    values = list(values)
    if not values:
        raise ValueError("mean of empty sequence")
    return sum(values) / len(values)


def round_area(x):
    """Round area in square metres to one decimal place using ROUND HALF AWAY FROM ZERO."""
    if x >= 0:
        return math.floor(x * 10 + 0.5) / 10
    else:
        return math.ceil(x * 10 - 0.5) / 10
