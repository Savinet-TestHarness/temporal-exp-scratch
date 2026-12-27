"""Number helpers. Every public function here must be documented in API.md."""


def mean(values):
    """Arithmetic mean of a non-empty sequence."""
    values = list(values)
    if not values:
        raise ValueError("mean of empty sequence")
    return sum(values) / len(values)


def mid_range(values):
    """Midpoint of min and max of a non-empty sequence."""
    values = list(values)
    if not values:
        raise ValueError("mid_range of empty sequence")
    return (min(values) + max(values)) / 2
