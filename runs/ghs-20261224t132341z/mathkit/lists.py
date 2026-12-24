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


def flatten(lists):
    """Concatenate a list of lists into one list, one level deep.

    Args:
        lists: List of lists to flatten

    Returns:
        Single list containing all items from the sublists
    """
    result = []
    for sublist in lists:
        result.extend(sublist)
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


def window(items, size):
    """Return all consecutive windows of length size as a list of tuples.

    Args:
        items: Sequence to get windows from
        size: Length of each window

    Returns:
        List of tuples, each containing size items. Returns [] if size > len(items).

    Raises:
        ValueError: If size < 1
    """
    if size < 1:
        raise ValueError("size must be at least 1")

    items = list(items)
    if size > len(items):
        return []

    result = []
    for i in range(len(items) - size + 1):
        result.append(tuple(items[i:i + size]))
    return result
