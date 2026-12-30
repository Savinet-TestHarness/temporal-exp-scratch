"""Unit conversion helpers. Every public function here must be documented in API.md."""

ACRE_M2 = 4046.8564224
SQFT_PER_M2 = 10.7639104
SQYD_PER_M2 = 1.19599005


def to_sqft(m2: float) -> float:
    """Convert square metres to square feet."""
    return m2 * SQFT_PER_M2


def to_acres(m2: float) -> float:
    """Square metres to acres."""
    return m2 / ACRE_M2


def to_sqyd(m2: float) -> float:
    """Area in square metres converted to square yards."""
    return m2 * SQYD_PER_M2
