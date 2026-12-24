"""String helpers."""


def normalize_space(text):
    """Collapse runs of whitespace into single spaces and strip the ends."""
    return " ".join(text.split())


def truncate(text, width):
    """Return text unchanged if length <= width, otherwise truncate to width-3 chars + '...'."""
    if width < 3:
        raise ValueError("width must be at least 3")
    if len(text) <= width:
        return text
    return text[:width - 3] + "..."
