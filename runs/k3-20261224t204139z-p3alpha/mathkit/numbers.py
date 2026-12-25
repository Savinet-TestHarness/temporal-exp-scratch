"""Number helpers. Every public function here must be documented in API.md."""


def mean(values):
    """Arithmetic mean of a non-empty sequence."""
    values = list(values)
    if not values:
        raise ValueError("mean of empty sequence")
    return sum(values) / len(values)


def clamp(x, lo, hi):
    """Return x limited to the closed range [lo, hi].

    Raises ValueError if lo > hi.
    """
    if lo > hi:
        raise ValueError("lo must be <= hi")
    return max(lo, min(x, hi))


def quad(x):
    """Return 4 * x."""
    return 4 * x


def sign3(x):
    """Return the sign of x: -1 if x < 0, 0 if x == 0, 1 if x > 0."""
    if x < 0:
        return -1
    elif x > 0:
        return 1
    else:
        return 0


def triple(x):
    """Return 3 times x."""
    return 3 * x


def quad_065803(x):
    """Return 4 * x."""
    return 4 * x


def cube(x):
    """Return x * x * x."""
    return x * x * x
