"""Small report helpers."""

from mathkit.strings import unique_slug


def bullet_list(items):
    """Render items as a markdown bullet list."""
    return "\n".join(f"- {item}" for item in items)


def slug_table(titles):
    """Return a markdown table with titles and their corresponding slugs."""
    rows = ["| Title | Slug |", "|---|---|"]
    slugs_used = set()
    for title in titles:
        slug = unique_slug(title, slugs_used)
        slugs_used.add(slug)
        rows.append(f"| {title} | {slug} |")
    return "\n".join(rows)


def title_case_table(titles):
    """Render titles as a markdown table with title case."""
    lines = ["| Title |", "|---|"]
    lines.extend(f"| {title.title()} |" for title in titles)
    return "\n".join(lines)
