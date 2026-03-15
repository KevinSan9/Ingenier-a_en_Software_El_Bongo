import math


def rectangle_perimeter(base: float, height: float) -> float:
    """Return the perimeter of a rectangle."""
    if base <= 0 or height <= 0:
        raise ValueError("Base and height must be positive.")
    return 2 * (base + height)


def circle_perimeter(radius: float) -> float:
    """Return the circumference of a circle."""
    if radius <= 0:
        raise ValueError("Radius must be positive.")
    return 2 * math.pi * radius


def triangle_perimeter(side_a: float, side_b: float, side_c: float) -> float:
    """Return the perimeter of a triangle."""
    if side_a <= 0 or side_b <= 0 or side_c <= 0:
        raise ValueError("All triangle sides must be positive.")
    if (
        side_a + side_b <= side_c
        or side_a + side_c <= side_b
        or side_b + side_c <= side_a
    ):
        raise ValueError("The given sides do not form a valid triangle.")
    return side_a + side_b + side_c
