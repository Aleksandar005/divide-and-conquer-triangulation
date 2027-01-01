"""Tests for dctri/algorithm/hull.py"""

from dctri.algorithm.geometry import *
from dctri.tools.generators import *
from dctri.algorithm.hull import *
from dctri.algorithm.triangulation import *

def slow_bridge(left, right, wrong_side):
    """Try all pairs (a, b), no point may be on the wrong side of the line ab"""
    best = None
    for a in left:
        for b in right:
            is_bridge = True
            for point in left + right:
                if orientation(a, b, point) == wrong_side:
                    is_bridge = False

            if is_bridge:
                if best is None or (a >= best[0] and b <= best[1]):
                    best = (a, b)
    return best

def check_bridges(left, right):
    """Compare the fast bridges with the slow ones"""
    a, b = lower_bridge(left, right)
    assert (left[a], right[b]) == slow_bridge(left, right, RIGHT)

    a, b = upper_bridge(left, right)
    assert (left[a], right[b]) == slow_bridge(left, right, LEFT)

def test_bridges_on_one_line_connect_the_closest_points():
    left = triangulate_base([Point(0, 0), Point(1, 0), Point(2, 0)]).hull
    right = triangulate_base([Point(3, 0), Point(4, 0), Point(5, 0)]).hull

    a, b = lower_bridge(left, right)
    assert (left[a], right[b]) == (Point(2, 0), Point(3, 0))
    a, b = upper_bridge(left, right)
    assert (left[a], right[b]) == (Point(2, 0), Point(3, 0))

def test_bridges_between_base_cases():
    for seed in range(500):
        for n in [4, 5, 6]:
            points = random_points(n, size=3, seed=seed)
            left_points, right_points = split_in_half(points)
            left = triangulate_base(left_points).hull
            right = triangulate_base(right_points).hull
            check_bridges(left, right)

def half_hull(points):
    """One chain of the hull; always turns left or goes straight"""
    chain = []
    for point in points:
        while len(chain) >= 2 and orientation(chain[-2], chain[-1], point) == RIGHT:
            chain.pop()
        chain.append(point)

    return chain

def make_hull(points):
    """Convex hull of sorted points, counterclockwise form the leftmost point"""
    lower = half_hull(points)
    upper = half_hull(list(reversed(points)))

    return lower[:-1] + upper[:-1]

def test_bridges_between_big_hulls():
    left_circle = circle_points(40)
    right_circle = []
    for point in left_circle:
        right_circle.append(Point(point.x + 3000, point.y + 500))
    check_bridges(make_hull(left_circle), make_hull(right_circle))

    for seed in range(100):
        for size in [100, 8]:
            points = random_points(40, size=size, seed=seed)
            left_points, right_points = split_in_half(points)
            check_bridges(make_hull(left_points), make_hull(right_points))

def test_hull_after_merging_is_the_convex_hull_of_all_points():
    for seed in range(200):
        for size in [100, 5]:
            points = random_points(30, size=size, seed=seed)
            assert triangulate(points).hull == make_hull(points)

    for dx, dy in [(2, 1), (1, 0), (0, 1)]:
        for n in range(4, 20):
            points = collinear_points(n, dx, dy)
            assert triangulate(points).hull == make_hull(points)