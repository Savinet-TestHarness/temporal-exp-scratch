"""List helpers."""


def chunk(items, size):
    """Split a list into consecutive lists of length `size`.

    The last list may be shorter if the total length is not evenly divisible.
    Raises ValueError if size < 1.

    Example:
        chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    """
    if size < 1:
        raise ValueError("size must be at least 1")

    result = []
    for i in range(0, len(items), size):
        result.append(items[i:i + size])
    return result
