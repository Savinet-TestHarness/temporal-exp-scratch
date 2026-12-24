"""String helpers."""

import re


def normalize_space(text):
    """Collapse runs of whitespace into single spaces and strip the ends."""
    return " ".join(text.split())


def slugify(text):
    """Convert text to a URL-friendly slug.

    Lowercases the text; replaces runs of non-alphanumeric characters with a
    single dash; strips leading and trailing dashes.
    """
    text = text.lower()
    text = re.sub(r'[^a-z0-9]+', '-', text)
    text = text.strip('-')
    return text


def unique_slug(text, existing):
    """Generate a unique slug by appending numbers if the slug is already taken.

    If slugify(text) is not in existing, return it. Otherwise append '-2', '-3', ...
    and return the first one not in existing.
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
