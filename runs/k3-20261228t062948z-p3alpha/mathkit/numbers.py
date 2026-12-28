"""Number helpers. Every public function here must be documented in API.md."""

from decimal import Decimal, ROUND_HALF_UP


def mean(values):
    """Arithmetic mean of a non-empty sequence."""
    values = list(values)
    if not values:
        raise ValueError("mean of empty sequence")
    return sum(values) / len(values)


def round_area(x):
    """Round an area in square metres to one decimal place.

    Uses round-half-away-from-zero rounding:
    1.45 → 1.5, 7.25 → 7.3, 0.05 → 0.1, −0.05 → −0.1
    """
    d = Decimal(str(x))
    quantized = d.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    return float(quantized)
