"""String helpers."""


def normalize_space(text):
    """Collapse runs of whitespace into single spaces and strip the ends."""
    return " ".join(text.split())


def truncate(text, width):
    """Truncate text to specified width.

    If len(text) <= width, return text unchanged.
    Otherwise return the first (width - 3) characters followed by '...'
    for a total length of exactly width characters.

    Raises ValueError if width < 3.
    """
    if width < 3:
        raise ValueError(f"width must be at least 3, got {width}")

    if len(text) <= width:
        return text

    return text[: width - 3] + "..."
