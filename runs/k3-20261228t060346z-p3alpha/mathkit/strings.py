"""String helpers."""


def normalize_space(text):
    """Collapse runs of whitespace into single spaces and strip the ends."""
    return " ".join(text.split())


def truncate(text, width):
    """Truncate text to the given width, adding '...' if truncated.

    Returns text unchanged if len(text) <= width.
    Otherwise returns the first width-3 characters followed by '...',
    giving a result with exactly `width` characters.

    Args:
        text: The string to truncate.
        width: The maximum width of the result.

    Returns:
        The truncated text.

    Raises:
        ValueError: If width < 3.
    """
    if width < 3:
        raise ValueError("width must be at least 3")

    if len(text) <= width:
        return text

    return text[:width - 3] + "..."
