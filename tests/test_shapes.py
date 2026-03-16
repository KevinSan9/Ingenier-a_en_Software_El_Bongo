import math
import pytest

from geo_calc import (
    rectangle_area,
    circle_area,
    triangle_area,
    trapezoid_area,
    parallelepiped_volume,
    cone_volume,
    sphere_volume,
    cylinder_volume,
    rectangle_perimeter,
    circle_perimeter,
    triangle_perimeter,
)


def test_rectangle_area() -> None:
    assert rectangle_area(10, 5) == 50


def test_circle_area() -> None:
    assert circle_area(1) == pytest.approx(math.pi)


def test_triangle_area() -> None:
    assert triangle_area(10, 4) == 20


def test_trapezoid_area() -> None:
    assert trapezoid_area(10, 5, 4) == 30


def test_parallelepiped_volume() -> None:
    assert parallelepiped_volume(2, 3, 4) == 24


def test_cone_volume() -> None:
    assert cone_volume(1, 3) == pytest.approx(math.pi)


def test_sphere_volume() -> None:
    assert sphere_volume(1) == pytest.approx((4 / 3) * math.pi)


def test_cylinder_volume() -> None:
    assert cylinder_volume(1, 3) == pytest.approx(3 * math.pi)


def test_rectangle_perimeter() -> None:
    assert rectangle_perimeter(10, 5) == 30


def test_circle_perimeter() -> None:
    assert circle_perimeter(1) == pytest.approx(2 * math.pi)


def test_triangle_perimeter() -> None:
    assert triangle_perimeter(3, 4, 5) == 12


def test_rectangle_perimeter_negative_values() -> None:
    with pytest.raises(ValueError):
        rectangle_perimeter(-2, 5)


def test_circle_perimeter_negative_radius() -> None:
    with pytest.raises(ValueError):
        circle_perimeter(-1)


def test_triangle_perimeter_invalid_triangle() -> None:
    with pytest.raises(ValueError):
        triangle_perimeter(1, 2, 10)
