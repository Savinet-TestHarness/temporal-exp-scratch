"""String helpers."""


def normalize_space(text):
    """Collapse runs of whitespace into single spaces, strip the ends, and convert to lowercase."""
    return " ".join(text.split()).lower()
