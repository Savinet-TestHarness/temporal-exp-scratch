"""String helpers."""

import re


def normalize_space(text):
    """Collapse runs of whitespace into single spaces and strip the ends."""
    return " ".join(text.split())


def slugify(text):
    """Convert text to a URL-friendly slug.

    Lowercases the text; replaces runs of non-alphanumeric characters with
    single dashes; strips leading and trailing dashes.
    """
    text = text.lower()
    text = re.sub(r'[^a-z0-9]+', '-', text)
    return text.strip('-')


def unique_slug(text, existing):
    """Return a unique slug based on text, avoiding ones in existing set.

    If slugify(text) is not in existing, return it.
    Otherwise, append '-2', '-3', ... until finding one not in existing.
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


def truncate(text, width):
    """Return text unchanged if len(text) <= width; otherwise truncate with '...'."""
    if width < 3:
        raise ValueError("width must be at least 3")
    if len(text) <= width:
        return text
    return text[:width - 3] + "..."
