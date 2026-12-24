"""Small report helpers."""

from mathkit.strings import unique_slug


def bullet_list(items):
    """Render items as a markdown bullet list."""
    return "\n".join(f"- {item}" for item in items)


def slug_table(titles):
    """Render titles and their slugs as a markdown table."""
    lines = ["| Title | Slug |", "|---|---|"]
    slugs_used = set()
    for title in titles:
        slug = unique_slug(title, slugs_used)
        slugs_used.add(slug)
        lines.append(f"| {title} | {slug} |")
    return "\n".join(lines)
