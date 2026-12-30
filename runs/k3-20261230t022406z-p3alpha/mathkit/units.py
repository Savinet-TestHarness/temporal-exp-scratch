"""Unit conversion helpers. Every public function here must be documented in API.md."""


def to_sqft(m2):
    """Convert square metres to square feet.

    Args:
        m2: area in square metres

    Returns:
        area in square feet
    """
    return m2 * 10.7639104


def to_acres(m2):
    """Square metres to acres."""
    return m2 / 4046.8564224
