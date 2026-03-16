import math


def parallelepiped_volume(length: float, width: float, height: float) -> float:
    """Return the volume of a parallelepiped."""
    return length * width * height


def cone_volume(radius: float, height: float) -> float:
    """Return the volume of a cone."""
    return (math.pi * radius**2 * height) / 3


def sphere_volume(radius: float) -> float:
    """Return the volume of a sphere."""
    return (4 / 3) * math.pi * radius**3


def cylinder_volume(radius: float, height: float) -> float:
    """Return the volume of a cylinder."""
    return math.pi * radius**2 * height
