"""Tests for dctri/algorithm/naive.py"""

from dctri.algorithm.naive import *
from dctri.algorithm.triangulation import *
from dctri.tools.generators import *

def total_area(triangles):
    """Twice the area of all triangles together"""
    total = 0
    for a, b, c in triangles:
        total = total + cross(a, b, c)

    return total

def test_collinear_points_are_joined_only_to_neighbours():
    # Duza duz bi presla preko tacke izmedju, pa ostaju samo 4 kratke
    points = collinear_points(5)
    edges = naive_edges(points)
    assert edges == [(points[0], points[1]), (points[1], points[2]),
                     (points[2], points[3]), (points[3], points[4])]
    assert naive_triangulate(points) == []


def test_triangle_around_a_point_is_not_counted():
    # Tacka (3, 2) je unutra, pa postoje samo tri manja trougla
    triangles = naive_triangulate([(0, 0), (6, 0), (3, 6), (3, 2)])
    assert len(triangles) == 3
    assert total_area(triangles) == 36


def test_both_algorithms_agree():
    examples = [grid_points(4, 4), circle_points(15)]
    for seed in range(50):
        # Mali kvadrat daje mnogo kolinearnih tacaka
        examples.append(random_points(12, size=6, seed=seed))

    for points in examples:
        naive = naive_triangulate(points)
        fast = triangulate(points).triangles
        assert len(naive) == len(fast)
        assert total_area(naive) == total_area(fast)

        assert all_points_used(points, naive)
        assert no_points_inside(points, naive)
        assert no_edges_cross(naive)