"""List helpers."""


def chunk(items, size):
    """Split a list into consecutive lists of length size.

    The last list may be shorter if items don't divide evenly.
    Raises ValueError if size < 1.
    """
    if size < 1:
        raise ValueError("size must be at least 1")
    result = []
    for i in range(0, len(items), size):
        result.append(items[i : i + size])
    return result
