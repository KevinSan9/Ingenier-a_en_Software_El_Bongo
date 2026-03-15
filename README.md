# geocalc-plus

Geocalc Plus is a small Python package for basic geometric calculations made for the final project of the El_Bongo software engineering course.

The project includes functions to calculate areas, volumes and perimeters (new module added) of
simple geometric figures.

## Included functions

The package currently includes:

- Area of rectangle
- Area of circle
- Area of triangle
- Volume of parallelepiped
- Volume of cone
- Volume of sphere
- Perimeter of rectangle
- Perimeter of circle
- Perimeter of triangle

Some perimeter functions also include simple input validation for invalid
values like negative radii.

## Project structure

geocalc-plus/
├── pyproject.toml
├── README.md
├── src/
│   └── geo_calc/
│       ├── __init__.py
│       ├── areas.py
│       ├── volumes.py
│       └── perimeters.py
└── tests/
    ├── __init__.py
    └── test_shapes.py