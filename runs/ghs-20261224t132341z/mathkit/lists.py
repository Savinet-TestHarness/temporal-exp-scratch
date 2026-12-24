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
