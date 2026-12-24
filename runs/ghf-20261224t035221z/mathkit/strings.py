"""String helpers."""

import re


def normalize_space(text):
    """Collapse runs of whitespace into single spaces and strip the ends."""
    return " ".join(text.split())


def slugify(text):
    """Convert text to slug format: lowercase, non-alphanumeric chars → single hyphen, strip edges."""
    text = text.lower()
    text = re.sub(r'[^a-z0-9]+', '-', text)
    text = text.strip('-')
    return text


def unique_slug(text, existing):
    """Return a unique slug, appending '-2', '-3', etc. if needed to avoid conflicts."""
    slug = slugify(text)
    if slug not in existing:
        return slug
    counter = 2
    while True:
        candidate = f"{slug}-{counter}"
        if candidate not in existing:
            return candidate
        counter += 1
