"""List helpers."""


def chunk(items, size):
    """Split a list into consecutive lists of length size.

    The last chunk may be shorter than size.

    Args:
        items: A sequence to split
        size: The size of each chunk

    Returns:
        A list of lists, each with up to size elements

    Raises:
        ValueError: If size < 1
    """
    if size < 1:
        raise ValueError("size must be >= 1")

    result = []
    for i in range(0, len(items), size):
        result.append(list(items[i:i+size]))
    return result
