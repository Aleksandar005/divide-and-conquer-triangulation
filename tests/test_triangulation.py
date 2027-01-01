"""Tests for dctri/algorithm/triangulation.py"""

from itertools import combinations, permutations
import random

from dctri.algorithm.geometry import *
from dctri.tools.generators import *
from dctri.algorithm.triangulation import *
from dctri.tools.validation import *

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

def test_every_subset_of_a_small_grid():
    # Mreza 3 x 3 ima 9 tacaka. Proveravamo svaki izbor od bar 2 tacke
    grid = grid_points(3, 3)
    for n in range(2, 10):
        for subset in combinations(grid, n):
            check_triangulation(subset)

def test_long_line_and_one_point_off_it():
    # Vodoravna, uspravna i kosa prava, svaka sa tri polozaja dodatne tacke
    for dx, dy in [(1, 0), (0, 1), (2, 1)]:
        line = collinear_points(20, dx, dy)
        for extra in [Point(-5, 3), Point(7, 8), Point(100, 3)]:
            points = line + [extra]
            check_triangulation(points)
            # Svaki od 19 delova prave pravi po jedan trougao sa dodatnom tackom
            
            assert len(triangulate(points).triangles) == 19

def test_duplicates_and_order_do_not_matter():
    for seed in range(50):
        points = random_points(30, size = 8, seed = seed)
        # Svaku tacku ponovimo tri puta i sve ispremenstamo
        repeated = points * 3
        random.Random(seed).shuffle(repeated)
        assert triangulate(repeated) == triangulate(points)

def test_huge_coordinates_are_still_exact():
    big = 10 ** 20
    points = []
    for i in range(-4, 5):
        points.append(Point(i * big, i * big))
    assert triangulate(points).triangles == []

    # Srednju tacku pomerimo samo za 1, pa vise nisu sve na istoj pravoj
    points[4] = Point(0, 1)
    check_triangulation(points)
    assert len(triangulate(points).triangles) == 7