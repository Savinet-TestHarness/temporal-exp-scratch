"""List helpers."""


def chunk(items, size):
    """Split a list into consecutive lists of length size.

    Args:
        items: A list to split.
        size: The size of each chunk.

    Returns:
        A list of lists, where each sublist has at most `size` elements.
        The last sublist may have fewer elements.

    Raises:
        ValueError: If size < 1.
    """
    if size < 1:
        raise ValueError("size must be at least 1")

    result = []
    for i in range(0, len(items), size):
        result.append(items[i:i + size])
    return result
