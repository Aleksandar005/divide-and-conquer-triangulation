"""Tests for the recorder steps, which the animation is made from"""

from dctri.drawing.animation import *

def check_steps(points):
    """The recorded steps must lead to the same result as the algorithm"""
    result = triangulate(points)

    steps = []
    assert triangulate(points, steps) == result

    triangles, hulls, bridges = picture_after(steps, len(steps) - 1)
    assert triangles == result.triangles
    assert hulls == [result.hull]
    assert bridges == []

def test_steps_for_a_square():
    steps = []
    triangulate([(0, 0), (4, 0), (4, 4), (0, 4)], steps)

    kinds = []
    for step in steps:
        kinds.append(step.kind)

    assert kinds == ["split", "base", "base", "lower", "upper",
                     "triangle", "triangle", "merged"]

    # Left side is x = 0, right side is x = 4
    assert steps[3].data == (Point(0, 0), Point(4, 0))
    assert steps[4].data == (Point(0, 4), Point(4, 4))

def test_last_picture_is_the_result():
    for seed in range(100):
        for n in [2, 3, 4, 5, 12, 31]:
            check_steps(random_points(n, size=10, seed=seed))

def test_last_picture_for_degenerate_sets():
    check_steps(collinear_points(20, 2, 1))
    check_steps(collinear_points(20, 0, 1))
    check_steps(grid_points(5, 6))
    check_steps(circle_points(24))