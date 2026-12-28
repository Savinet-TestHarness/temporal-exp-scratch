"""Unit conversion helpers. Every public function here must be documented in API.md."""


def to_hectares(m2):
    """Convert square metres to hectares."""
    return m2 / 10000


def to_acres(m2):
    """Convert square metres to acres."""
    return m2 / 4046.8564224
