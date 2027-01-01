"""Tests for dctri/tools/generators.py"""

import pytest

from dctri.tools.generators import *
from dctri.algorithm.geometry import *

def test_random_points_reproducibile_and_fill_whole_square():
    assert random_points(50, seed=7) == random_points(50, seed = 7)
    assert random_points(50, seed = 7) != random_points(50, seed = 8)

    points = random_points(16, size = 3, seed = 1)
    assert len(points) == 16
    assert len(set(points)) == 16

    with pytest.raises(ValueError):
        random_points(17, size=3)


def test_collinear_points_are_really_collinear():
    points = collinear_points(6, -3, 2)
    assert points[0] == Point(-15, 10)

    for i in range(len(points) - 2):
        assert orientation(points[i], points[i+1], points[i+2]) == COLLINEAR


def test_circle_with_small_radius_loses_duplicates():
    points = circle_points(100, radius = 5)
    assert len(points) < 100
    assert len(set(points)) == len(points)
    assert points == sorted(points)