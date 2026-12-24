"""String helpers."""

import re


def normalize_space(text):
    """Collapse runs of whitespace into single spaces and strip the ends."""
    return " ".join(text.split())


def slugify(text):
    """Convert text to a URL-friendly slug."""
    text = text.lower()
    text = re.sub(r'[^a-z0-9]+', '-', text)
    text = text.strip('-')
    return text


def truncate(text, width):
    """Return text unchanged if len(text) <= width, else first width-3 chars + '...'."""
    if width < 3:
        raise ValueError("width must be >= 3")
    if len(text) <= width:
        return text
    return text[:width - 3] + "..."
