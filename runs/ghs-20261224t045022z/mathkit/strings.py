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


def unique_slug(text, existing):
    """Return a unique slug, appending -2, -3, etc. if the base slug is already taken."""
    slug = slugify(text)
    if slug not in existing:
        return slug

    counter = 2
    while True:
        candidate = f"{slug}-{counter}"
        if candidate not in existing:
            return candidate
        counter += 1
