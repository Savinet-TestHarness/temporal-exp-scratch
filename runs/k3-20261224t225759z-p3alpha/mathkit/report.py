"""Small report helpers."""

import math

from mathkit.numbers import mean


def bullet_list(items):
    """Render items as a markdown bullet list."""
    return "\n".join(f"- {item}" for item in items)


def stats_line(values):
    """Return string with count, mean, and stdev formatted to 2 decimals."""
    values = list(values)
    n = len(values)
    m = mean(values)
    variance = sum((x - m) ** 2 for x in values) / n
    stdev = math.sqrt(variance)
    return f"n={n} mean={m:.2f} stdev={stdev:.2f}"
