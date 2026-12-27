"""List helpers."""


def chunk(items, size):
    """Split a list into consecutive lists of length size.

    The last chunk may be shorter if items count is not evenly divisible.

    Args:
        items: A list to split.
        size: Length of each chunk.

    Returns:
        A list of lists, each with up to 'size' items.

    Raises:
        ValueError: If size is less than 1.
    """
    if size < 1:
        raise ValueError("size must be at least 1")

    result = []
    for i in range(0, len(items), size):
        result.append(items[i:i+size])
    return result
