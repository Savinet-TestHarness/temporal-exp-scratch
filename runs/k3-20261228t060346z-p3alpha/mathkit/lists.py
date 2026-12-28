"""List helpers. Every public function here must be documented in API.md."""


def chunk(items, size):
    """Split a list into consecutive chunks of length size.

    The last chunk may be shorter than size. Raises ValueError if size < 1.
    """
    if size < 1:
        raise ValueError("chunk size must be at least 1")

    result = []
    for i in range(0, len(items), size):
        result.append(items[i:i + size])
    return result
