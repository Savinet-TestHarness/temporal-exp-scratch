"""List helpers. Every public function here must be documented in API.md."""


def chunk(items, size):
    """Split a list into consecutive lists of length size.

    The last list may be shorter if items don't divide evenly.

    Args:
        items: Sequence to chunk
        size: Length of each chunk

    Returns:
        List of lists, each containing at most size items

    Raises:
        ValueError: If size < 1
    """
    if size < 1:
        raise ValueError("size must be at least 1")

    items = list(items)
    result = []
    for i in range(0, len(items), size):
        result.append(items[i:i + size])
    return result


def dedupe(items):
    """Return a new list without duplicates, keeping the first occurrence.

    Maintains the original order of items.

    Args:
        items: Sequence to deduplicate

    Returns:
        List with duplicates removed, keeping first occurrence of each item
    """
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result
