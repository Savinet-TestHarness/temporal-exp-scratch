"""String helpers."""

import re


def normalize_space(text):
    """Collapse runs of whitespace into single spaces and strip the ends."""
    return " ".join(text.split())


def slugify(text):
    """Convert text to a slug (lowercase, hyphens for non-alphanumeric runs)."""
    text = text.lower()
    text = re.sub(r'[^a-z0-9]+', '-', text)
    text = text.strip('-')
    return text


def unique_slug(text, existing):
    """Generate a unique slug, appending a number suffix if needed.

    Returns slugify(text) if not in existing, else appends -2, -3, ...
    until finding one not in existing.
    """
    slug = slugify(text)
    if slug not in existing:
        return slug

    counter = 2
    while True:
        candidate = f"{slug}-{counter}"
        if candidate not in existing:
            return candidate
        counter += 1
