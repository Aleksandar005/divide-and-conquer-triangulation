"""Tests for dctri/triangulation.py"""

from itertools import permutations

from dctri.geometry import *
from dctri.generators import *
from dctri.triangulation import *
from dctri.validation import *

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

def double_area(polygon):
    """Twice the area of a counterclockwise convex polygon"""
    total = 0
    for i in range(1, len(polygon) - 1):
        total = total + cross(polygon[0], polygon[i], polygon[i + 1])

    return total

def check_triangulation(points):
    """All the checks that a correct triangulation has to pass"""
    result = triangulate(points)

    area = 0
    for a, b, c in result.triangles:
        assert orientation(a, b, c) == LEFT
        area = area + cross(a, b, c)

    assert len(result.triangles) == 2 * len(points) - len(result.hull) - 2
    assert area == double_area(result.hull)

    # Kad su sve tacke na jednoj pravoj, trouglova nema, pa ni temena
    if len(result.triangles) > 0:
        assert all_points_used(points, result.triangles)
    assert no_points_inside(points, result.triangles)
    assert no_edges_cross(result.triangles)

def test_merging_does_not_swallow_a_point():
    points = [(0, 0), (0, 4), (2, 1), (4, 0)]
    result = triangulate(points)
    assert len(result.triangles) == 3
    for triangle in result.triangles:
        assert Point(2, 1) in triangle

def test_triangles_cover_by_the_whole_hull():
    for seed in range(200):
        for size in [100, 5]:
            check_triangulation(random_points(30, size=size, seed=seed))

    check_triangulation(grid_points(5, 6))
    check_triangulation(circle_points(50))

def test_thousands_of_small_random_sets():
    # Mreza 5 x 5 ima malo mesta, pa su kolinearne tacke i isti x vrlo cesti
    for seed in range(1000):
        for n in [4, 7, 12]:
            check_triangulation(random_points(n, size = 4, seed = seed))