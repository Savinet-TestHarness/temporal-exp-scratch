"""List helpers. Every public function here must be documented in API.md."""


def chunk(items, size):
    """Split a list into consecutive lists of length size (the last may be shorter)."""
    if size < 1:
        raise ValueError("size must be at least 1")
    result = []
    for i in range(0, len(items), size):
        result.append(items[i : i + size])
    return result


def window(items, size):
    """Return all consecutive windows of length size as a list of tuples."""
    if size < 1:
        raise ValueError("size must be at least 1")
    if size > len(items):
        return []
    result = []
    for i in range(len(items) - size + 1):
        result.append(tuple(items[i : i + size]))
    return result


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
    for lst in lists:
        result.extend(lst)
    return result
