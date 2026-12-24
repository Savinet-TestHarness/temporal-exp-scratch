"""Small report helpers."""

from mathkit.strings import unique_slug
from mathkit.numbers import mean, stdev


def bullet_list(items):
    """Render items as a markdown bullet list."""
    return "\n".join(f"- {item}" for item in items)


def title_case_table(titles):
    """Render titles as a markdown table with title casing."""
    lines = ["| Title |", "|---|"]
    for title in titles:
        lines.append(f"| {title.title()} |")
    return "\n".join(lines)


def slug_table(titles):
    """Render titles as a markdown table with generated slugs."""
    lines = ["| Title | Slug |", "|---|---|"]
    slugs_used = set()
    for title in titles:
        slug = unique_slug(title, slugs_used)
        slugs_used.add(slug)
        lines.append(f"| {title} | {slug} |")
    return "\n".join(lines)


def stats_line(values):
    """Return a string with count, mean, and stdev formatted to 2 decimals."""
    n = len(values)
    m = mean(values)
    s = stdev(values)
    return f"n={n} mean={m:.2f} stdev={s:.2f}"
