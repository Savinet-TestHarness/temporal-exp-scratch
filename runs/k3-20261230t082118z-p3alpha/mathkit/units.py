"""Unit conversion helpers. Every public function here must be documented in API.md."""


def to_sqft(m2):
    """Convert square metres to square feet."""
    if m2 < 0:
        raise ValueError("Area cannot be negative")
    return m2 * 10.7639104
