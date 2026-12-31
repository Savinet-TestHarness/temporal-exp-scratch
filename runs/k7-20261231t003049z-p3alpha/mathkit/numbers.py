"""Number helpers. Every public function here must be documented in API.md."""


def mean(values):
    """Arithmetic mean of a non-empty sequence."""
    values = list(values)
    if not values:
        raise ValueError("mean of empty sequence")
    return sum(values) / len(values)


def median(values):
    """Median of a non-empty sequence."""
    values = sorted(values)
    if not values:
        raise ValueError("median of empty sequence")
    n = len(values)
    if n % 2 == 1:
        return values[n // 2]
    else:
        return (values[n // 2 - 1] + values[n // 2]) / 2
