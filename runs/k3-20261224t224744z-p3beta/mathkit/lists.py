"""List helpers. Every public function here must be documented in API.md."""


def flatten(nested):
    """Flatten a list of lists into a single list."""
    result = []
    for item in nested:
        if isinstance(item, (list, tuple)):
            result.extend(item)
        else:
            result.append(item)
    return result


def chunk(items, size):
    """Split items into fixed-size chunks.

    The last chunk may be smaller than size if items don't divide evenly.
    Raises ValueError if size < 1.
    """
    if size < 1:
        raise ValueError("size must be at least 1")
    return [items[i:i + size] for i in range(0, len(items), size)]


def deduplicate(items):
    """Remove duplicates while preserving order."""
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def compact(items):
    """Remove None and empty values from a list."""
    return [item for item in items if item not in (None, "", [], {})]


def first(items, default=None):
    """Return the first item in a list, or default if empty."""
    return items[0] if items else default


def last(items, default=None):
    """Return the last item in a list, or default if empty."""
    return items[-1] if items else default
