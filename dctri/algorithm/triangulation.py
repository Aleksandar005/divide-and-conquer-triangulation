"""Divide and conquer triangulation of a point set"""

from typing import NamedTuple
from dctri.algorithm.geometry import *
from dctri.algorithm.hull import *

class Triangulation(NamedTuple):
    """Result of the algorithm for one group of points"""
    triangles: list
    hull: list

class Step(NamedTuple):
    """One moment of the algorithm, used for the animation"""
    kind: str
    data: object

def record(steps, kind, data):
    """Write one step into the list, if somebody asked for it"""
    if steps is not None:
        steps.append(Step(kind, data))

def triangulate_two(a, b):
    return Triangulation([], [a, b])

def triangulate_three(a, b, c):
    turn = orientation(a, b, c)

    if turn == LEFT:
        return Triangulation([(a, b, c)], [a, b, c])

    if turn == RIGHT:
        return Triangulation([(a, c, b)], [a, c, b])

    return Triangulation([], [a, b, c, b])

def triangulate_base(points):
    """Base case of the rescursion, 2 or 3 points"""
    if len(points) == 2:
        return triangulate_two(points[0], points[1])
    if len(points) == 3:
        return triangulate_three(points[0], points[1], points[2])

    raise ValueError("Base case need 2 or 3 points")

def split_in_half(points):
    """Split sorted points into the left and the right hald"""
    middle = len(points) // 2
    left = points[:middle]
    right = points[middle:]

    return left, right

def fill_gap(left, right, lower, upper, steps=None):
    """Triangles between two hulls, from the lower to the upper bridge"""
    triangles = []
    a, b = lower

    while (a, b) != upper:
        next_a = next_index(left, a)
        next_b = previous_index(right, b)

        left_ok = orientation(left[a], right[b], left[next_a]) == LEFT
        right_ok = orientation(left[a], right[b], right[next_b]) == LEFT

        if left_ok and right_ok:
            left_ok = orientation(left[next_a], right[b], right[next_b]) == LEFT
        if left_ok:
            triangles.append((left[a], right[b], left[next_a]))
            a = next_a
        else:
            triangles.append((left[a], right[b], right[next_b]))
            b = next_b

        record(steps, "triangle", triangles[-1])

    return triangles

def join_hulls(left, right, lower, upper):
    """Convex hull of both groups, from the leftmost point, counterclockwise"""
    lower_a, lower_b = lower
    upper_a, upper_b = upper

    if lower == upper:
        return left[:lower_a + 1] + right + [right[0]] + left[lower_a:]

    hull = left[:lower_a + 1]

    b = lower_b
    while b != upper_b:
        hull.append(right[b])
        b = next_index(right, b)
    hull.append(right[upper_b])

    a = upper_a
    while a != 0:
        hull.append(left[a])
        a = next_index(left, a)

    return hull

def merge(left, right, steps=None):
    """Join two neighbouring triangulations into one"""
    lower = lower_bridge(left.hull, right.hull)
    upper = upper_bridge(left.hull, right.hull)

    record(steps, "lower", (left.hull[lower[0]], right.hull[lower[1]]))
    record(steps, "upper", (left.hull[upper[0]], right.hull[upper[1]]))

    new_triangles = fill_gap(left.hull, right.hull, lower, upper, steps)
    triangles = left.triangles + right.triangles + new_triangles

    hull = join_hulls(left.hull, right.hull, lower, upper)
    record(steps, "merged", hull)

    return Triangulation(triangles, hull)

def triangulate_sorted(points, steps=None):
    """Triangulate points that are sorted and have no duplicates"""
    if len(points) <= 3:
        result = triangulate_base(points)
        record(steps, "base", result)
        return result

    left_points, right_points = split_in_half(points)
    record(steps, "split", (left_points, right_points))

    left = triangulate_sorted(left_points, steps)
    right = triangulate_sorted(right_points, steps)

    return merge(left, right, steps)
 

def triangulate(coordinates, steps=None):
    """Main function"""
    points = prepare_points(coordinates)

    if len(points) == 0:
        return Triangulation([], [])
    if len(points) == 1:
        return Triangulation([], [points[0]])

    return triangulate_sorted(points, steps)

def base_groups(points):
    """Groups of points that end up in the base cases, from left to right"""
    if len(points) <= 3:
        return [points]

    left_points, right_points = split_in_half(points)
    return base_groups(left_points) + base_groups(right_points)
    