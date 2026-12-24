"""Small report helpers."""

from mathkit.strings import unique_slug


def bullet_list(items):
    """Render items as a markdown bullet list."""
    return "\n".join(f"- {item}" for item in items)


def slug_table(titles):
    """Render titles as a markdown table with auto-generated unique slugs."""
    slugs_used = set()
    rows = ["| Title | Slug |", "|---|---|"]

    for title in titles:
        slug = unique_slug(title, slugs_used)
        slugs_used.add(slug)
        rows.append(f"| {title} | {slug} |")

    return "\n".join(rows)


def title_case_table(titles):
    """Render titles as a markdown table with title case formatting."""
    lines = ["| Title |", "|---|"]
    lines.extend(f"| {title.title()} |" for title in titles)
    return "\n".join(lines)
