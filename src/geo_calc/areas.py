import math


def rectangle_area(base: float, height: float) -> float:
    """Return the area of a rectangle."""
    return base * height


def circle_area(radius: float) -> float:
    """Return the area of a circle."""
    return math.pi * radius**2


def triangle_area(base: float, height: float) -> float:
    """Return the area of a triangle."""
    return (base * height) / 2
