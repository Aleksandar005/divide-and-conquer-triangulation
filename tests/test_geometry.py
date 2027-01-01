"""Tests for dctri/algorithm/geometry.py"""

from fractions import Fraction
import pytest

from dctri.algorithm.geometry import *

def test_orientation_basic_cases():
    a = make_point(0, 0)
    b = make_point(4, 0)
    assert orientation(a, b, make_point(1, 3)) == LEFT
    assert orientation(a, b, make_point(1, -2)) == RIGHT
    assert orientation(a, b, make_point(2, 0)) == COLLINEAR

def test_exact_arithmetic_where_float_fails():
    assert 0.1 * 0.9 - 0.3 * 0.3 != 0

    a = make_point(0, 0)
    b = make_point("0.1", "0.3")
    c = make_point("0.3", "0.9")
    assert orientation(a, b, c) == COLLINEAR


def test_prepare_points_sorts_and_removes_duplicates():
    raw = [(3, 1), (1, 2), (1, 0), (3, 1), (Fraction(2, 2), "2.0")]

    assert prepare_points(raw) == [Point(1, 0), Point(1, 2), Point(3, 1)]