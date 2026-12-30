"""Area unit conversions (toy fixture, revision 2)."""
ACRE_M2 = 4046.8564224  # square metres per acre
SQYD_PER_M2 = 1.19599005  # square yards per square metre
def to_acres(m2: float) -> float:
    """Area in square metres converted to acres."""
    return m2 / ACRE_M2
def to_sqyd(m2: float) -> float:
    """Area in square metres converted to square yards."""
    return m2 * SQYD_PER_M2
