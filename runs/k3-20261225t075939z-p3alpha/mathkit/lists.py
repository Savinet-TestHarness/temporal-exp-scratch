"""List helpers. Every public function here must be documented in API.md."""


def chunk(items, size):
    """Split a list into consecutive lists of length size.

    The last chunk may be shorter. Raises ValueError if size < 1.

    Example: chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    """
    if size < 1:
        raise ValueError("size must be at least 1")

    result = []
    items_list = list(items)
    for i in range(0, len(items_list), size):
        result.append(items_list[i:i + size])
    return result
