"""Area unit conversions."""


def to_sqft(m2):
    """Square metres to square feet."""
    if m2 < 0:
        raise ValueError("area must not be negative")
    return m2 * 10.7639104
