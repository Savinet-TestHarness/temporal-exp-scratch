"""Small report helpers."""


def bullet_list(items):
    """Render items as a markdown bullet list."""
    return "\n".join(f"- {item}" for item in items)


def title_case_table(titles):
    """Render titles as a markdown table with title case."""
    lines = ["| Title |", "|---|"]
    lines.extend(f"| {title.title()} |" for title in titles)
    return "\n".join(lines)


def slug_table(titles):
    """Render titles as a markdown table with their unique slugs."""
    from mathkit.strings import unique_slug

    lines = ["| Title | Slug |", "|---|---|"]
    slugs_used = set()

    for title in titles:
        slug = unique_slug(title, slugs_used)
        slugs_used.add(slug)
        lines.append(f"| {title} | {slug} |")

    return "\n".join(lines)
