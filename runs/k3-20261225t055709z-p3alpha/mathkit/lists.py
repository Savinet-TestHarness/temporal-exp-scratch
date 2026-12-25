"""List helpers."""


def chunk(items, size):
    """Split a list into consecutive lists of length size (the last may be shorter).

    Args:
        items: The list to split.
        size: The size of each chunk.

    Returns:
        A list of lists where each sublist has at most `size` elements.

    Raises:
        ValueError: If size < 1.
    """
    if size < 1:
        raise ValueError("size must be at least 1")

    result = []
    for i in range(0, len(items), size):
        result.append(items[i:i + size])
    return result


def first(items):
    return items[0] if items else None
