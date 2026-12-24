"""List helpers. Every public function here must be documented in API.md."""


def dedupe(items):
    """Return a new list without duplicates, keeping the first occurrence of each item."""
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def flatten(lists):
    """Concatenate a list of lists into one list, one level deep."""
    result = []
    for item_list in lists:
        result.extend(item_list)
    return result


def chunk(items, size):
    """Split a list into consecutive lists of length size (the last may be shorter)."""
    if size < 1:
        raise ValueError("size must be at least 1")
    result = []
    items_list = list(items)
    for i in range(0, len(items_list), size):
        result.append(items_list[i : i + size])
    return result


def window(items, size):
    """Return all consecutive windows of length size as a list of tuples."""
    if size < 1:
        raise ValueError("size must be at least 1")
    items_list = list(items)
    if size > len(items_list):
        return []
    result = []
    for i in range(len(items_list) - size + 1):
        result.append(tuple(items_list[i : i + size]))
    return result
