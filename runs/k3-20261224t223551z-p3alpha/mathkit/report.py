"""Small report helpers."""

from mathkit.numbers import mean, stdev


def bullet_list(items):
    """Render items as a markdown bullet list."""
    return "\n".join(f"- {item}" for item in items)


def stats_line(values):
    """Return statistics line with count, mean, and standard deviation."""
    values = list(values)
    n = len(values)
    m = mean(values)
    s = stdev(values)
    return f"n={n} mean={m:.2f} stdev={s:.2f}"
