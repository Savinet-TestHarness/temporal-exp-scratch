"""String helpers."""

import re


def normalize_space(text):
    """Collapse runs of whitespace into single spaces and strip the ends."""
    return " ".join(text.split())


def truncate(text, width):
    """Return text truncated to width characters, with '...' at the end if needed.

    If len(text) <= width, return text unchanged. Otherwise return the first
    (width-3) characters followed by '...', so the result has exactly width
    characters.

    Args:
        text: The text to truncate.
        width: The target width. Must be >= 3.

    Returns:
        The truncated text.

    Raises:
        ValueError: If width < 3.
    """
    if width < 3:
        raise ValueError("width must be >= 3")
    if len(text) <= width:
        return text
    return text[: width - 3] + "..."


def slugify(text):
    """Convert text to a URL-friendly slug.

    Lowercase the text, replace runs of non-alphanumeric characters with
    single dashes, and strip leading/trailing dashes.
    """
    text = text.lower()
    text = re.sub(r'[^a-z0-9]+', '-', text)
    text = text.strip('-')
    return text
