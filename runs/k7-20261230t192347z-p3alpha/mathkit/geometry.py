"""Geometry helpers. Every public function here must be documented in API.md."""


def rect_area(width, height):
    """Calculate the area of a rectangle.

    Args:
        width: Width of the rectangle.
        height: Height of the rectangle.

    Returns:
        The area (width * height).

    Raises:
        ValueError: If either width or height is negative.
    """
    if width < 0 or height < 0:
        raise ValueError("width and height must be non-negative")
    return width * height
