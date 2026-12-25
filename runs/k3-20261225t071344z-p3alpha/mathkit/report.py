"""Small report helpers."""

from mathkit.strings import normalize_space


def bullet_list(items):
    """Render items as a markdown bullet list."""
    return "\n".join(f"- {item}" for item in items)


def header_line(title):
    return '# ' + normalize_space(title)
