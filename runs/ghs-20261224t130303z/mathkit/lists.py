"""List helpers. Every public function here must be documented in API.md."""


def chunk(items, size):
    """Split a list into consecutive lists of length size (the last may be shorter)."""
    if size < 1:
        raise ValueError("size must be at least 1")
    result = []
    items_list = list(items)
    for i in range(0, len(items_list), size):
        result.append(items_list[i : i + size])
    return result
