"""String helpers."""

import re


def normalize_space(text):
    """Collapse runs of whitespace into single spaces and strip the ends."""
    return " ".join(text.split())


def slugify(text):
    """Convert text to a slug: lowercase, replace non-alphanumeric runs with single dashes, strip edges."""
    text = text.lower()
    text = re.sub(r'[^a-z0-9]+', '-', text)
    return text.strip('-')


def unique_slug(text, existing):
    """Return a unique slug, appending -2, -3, ... if necessary to avoid existing slugs."""
    base = slugify(text)
    if base not in existing:
        return base

    counter = 2
    while True:
        candidate = f"{base}-{counter}"
        if candidate not in existing:
            return candidate
        counter += 1
