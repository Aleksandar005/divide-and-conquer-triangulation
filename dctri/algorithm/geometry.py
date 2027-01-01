"""Basic geometric functions such as points, exact
arithmetics and orientation test"""

from fractions import Fraction
from typing import NamedTuple

type Number = int | Fraction

LEFT = 1 # C is to the left of segment AB
RIGHT = -1 # C is to the right of segment AB
COLLINEAR = 0 # A, B and C are on the same line

class Point(NamedTuple):
    x: Number
    y: Number

def to_exact(value) -> Number:
    """Number to exact number"""
    if isinstance(value, bool):
        raise TypeError("bool is not a coordinate")
    if isinstance(value, (int, Fraction)):
        return value
    if isinstance(value, (float, str)):
        return Fraction(value)

    raise TypeError(f"Unsupported coordinate type: {type(value).__name__}")

def make_point(x, y) -> Point:
    return Point(to_exact(x), to_exact(y))

def cross(o: Point, a: Point, b: Point) -> Number:
    return (a.x - o.x) * (b.y - o.y) - (a.y - o.y) * (b.x - o.x)

def orientation(a: Point, b: Point, c: Point) -> int:
    d = cross(a, b, c)
    if d > 0:
        return LEFT
    if d < 0:
        return RIGHT

    return COLLINEAR

def sort_points(points):
    """Sort points from left to right (if same then from below to above)"""
    return sorted(points)

def remove_duplicates(sorted_points):
    result = []
    for point in sorted_points:
        if len(result) == 0 or result[-1] != point:
            result.append(point)

    return result

def prepare_points(coordinates):
    """Build a sorted list of unique points from a list of (x, y) pairs."""
    points = []
    for x, y in coordinates:
        points.append(make_point(x, y))
    points = sort_points(points)
    points = remove_duplicates(points)

    return points
