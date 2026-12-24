"""String helpers."""

import re


def normalize_space(text):
    """Collapse runs of whitespace into single spaces and strip the ends."""
    return " ".join(text.split())


def truncate(text, width):
    """Return text unchanged if length <= width, otherwise truncate to width-3 chars + '...'."""
    if width < 3:
        raise ValueError("width must be at least 3")
    if len(text) <= width:
        return text
    return text[:width - 3] + "..."


def slugify(text):
    """Convert text to a URL-safe slug.

    Lowercase the text, replace runs of non-alphanumeric characters with
    single dashes, and strip leading/trailing dashes.
    """
    text = text.lower()
    text = re.sub(r'[^a-z0-9]+', '-', text)
    text = text.strip('-')
    return text
