"""Geometry helpers. Every public function here must be documented in API.md."""


def rect_area(width, height):
    """Area of a rectangle with the given width and height."""
    if width < 0:
        raise ValueError("width must not be negative")
    if height < 0:
        raise ValueError("height must not be negative")
    return width * height
