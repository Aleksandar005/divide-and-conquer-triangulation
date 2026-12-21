"""Divide and conque triangulation of a point set"""

from typing import NamedTuple
from dctri.geometry import *

class Triangulation(NamedTuple):
    """Result of the algorithm for one group of points"""
    triangles: list
    hull: list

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

def merge(left, right):
    """Join two neighbouring triangulations into one"""
    raise NotImplementedError("Merging is not written yet")

def triangulate_sorted(points):
    """Triangulate points that are sorted and have no diplicates"""
    if len(points) <= 3:
        return triangulate_base(points)

    left_points, right_points = split_in_half(points)

    left = triangulate_sorted(left_points)
    right = triangulate_sorted(right_points)

    return merge(left, right)

def triangulate(coordinates):
    """Main function"""
    points = prepare_points(coordinates)

    if len(points) == 0:
        return Triangulation([], [])
    if len(points) == 1:
        return Triangulation([], [points[0]])

    return triangulate_sorted(points)

def base_groups(points):
    """Groups of points that end up in the base cases, from left to right"""
    if len(points) <= 3:
        return [points]

    left_points, right_points = split_in_half(points)
    return base_groups(left_points) + base_groups(right_points)
    