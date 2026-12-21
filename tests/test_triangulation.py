"""Tests for dctri/triangulation.py"""

from itertools import permutations

from dctri.geometry import *
from dctri.generators import *
from dctri.triangulation import *

def test_three_points_give_counterclockwise_triangle_in_any_order():
    for order in permutations([(5, 1), (0, 0), (2, 4)]):
        result = triangulate(list(order))
        assert len(result.triangles) == 1
        a, b, c = result.triangles[0]
        assert orientation(a, b, c) == LEFT
        assert result.hull == [Point(0, 0), Point(5, 1), Point(2, 4)]

def test_three_collinear_points_keep_middle_point_in_hull():
    result = triangulate([(0, 5), (0, 0), (0, 2)])
    assert result.triangles == []
    assert result.hull == [Point(0, 0), Point(0, 2), Point(0, 5), Point(0, 2)]

def test_duplicates_can_turn_input_into_base_case():
    result = triangulate([(0, 0), (4, 0), (0, 0), (2, 3), (4, 0)])
    assert result.triangles == [(Point(0, 0), Point(4, 0), Point(2, 3))]

    result = triangulate([(1, 1), (1, 1)])
    assert result.triangles == []
    assert result.hull == [Point(1, 1)]

def test_division_never_leaves_a_single_point():
    for n in range(2, 41):
        points = random_points(n, seed=n)
        groups = base_groups(points)

        all_points = []
        for group in groups:
            assert len(group) == 2 or len(group) == 3
            all_points = all_points + group
        assert all_points == points

    points = grid_points(3, 3)
    assert base_groups(points) == [points[0:2], points[2:4], points[4:6], points[6:9]]