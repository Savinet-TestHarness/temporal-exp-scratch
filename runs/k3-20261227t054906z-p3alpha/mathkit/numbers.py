"""Number helpers. Every public function here must be documented in API.md."""

import math
from decimal import Decimal, ROUND_HALF_UP


def round_area(x):
    """Round an area in square metres to one decimal place using round half away from zero.

    When the second decimal digit is exactly 5, round the first decimal digit away from zero
    (upward for positive values).
    """
    d = Decimal(str(x))
    rounded = d.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    return float(rounded)


def mean(values):
    """Arithmetic mean of a non-empty sequence."""
    values = list(values)
    if not values:
        raise ValueError("mean of empty sequence")
    return sum(values) / len(values)


def variance(values):
    """Population variance (mean of squared deviations from mean) of a non-empty sequence."""
    values = list(values)
    if not values:
        raise ValueError("variance of empty sequence")
    m = mean(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def stdev(values):
    """Population standard deviation (square root of variance) of a non-empty sequence."""
    return math.sqrt(variance(values))
