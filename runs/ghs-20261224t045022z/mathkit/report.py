"""Small report helpers."""

from mathkit import numbers


def bullet_list(items):
    """Render items as a markdown bullet list."""
    return "\n".join(f"- {item}" for item in items)


def title_case_table(titles):
    """Render titles as a markdown table with title case."""
    rows = ["| Title |", "|---|"]
    rows.extend(f"| {title.title()} |" for title in titles)
    return "\n".join(rows)


def slug_table(titles):
    """Render titles and their unique slugs as a markdown table."""
    from mathkit.strings import unique_slug

    rows = ["| Title | Slug |", "|---|---|"]
    slugs_used = set()

    for title in titles:
        slug = unique_slug(title, slugs_used)
        slugs_used.add(slug)
        rows.append(f"| {title} | {slug} |")

    return "\n".join(rows)


def stats_line(values):
    """Return a string with count, mean, and stdev formatted to 2 decimals."""
    values_list = list(values)
    n = len(values_list)
    m = numbers.mean(values_list)
    s = numbers.stdev(values_list)
    return f"n={n} mean={m:.2f} stdev={s:.2f}"
