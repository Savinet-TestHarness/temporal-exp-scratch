"""String helpers."""


def normalize_space(text):
    """Collapse runs of whitespace into single spaces and strip the ends."""
    return " ".join(text.split())


def truncate(text, width):
    """Return text truncated to width characters, with '...' at the end if needed.

    Returns text unchanged if len(text) <= width.
    Otherwise returns the first (width-3) characters followed by '...'.
    Result has exactly `width` characters when truncated.
    Raises ValueError if width < 3.
    """
    if width < 3:
        raise ValueError("width must be at least 3")
    if len(text) <= width:
        return text
    return text[:width - 3] + "..."
