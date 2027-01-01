"""Tests for dctri/tools/validation.py: each check must catch a broken triangulation"""

from dctri.algorithm.geometry import *
from dctri.tools.validation import *

# Kvadrat iz kog pravimo namerno pokvarene triangulacije
A = Point(0, 0)
B = Point(4, 0)
C = Point(4, 4)
D = Point(0, 4)

def test_forgotten_corner_is_caught():
    # Samo pola kvadrata, trougao ABC je u redu, ali tacka D nije iskoriscena
    points = [A, B, C, D]
    triangles = [(A, B, C)]

    assert not all_points_used(points, triangles)
    assert no_points_inside(points, triangles)
    assert no_edges_cross(triangles)

def test_point_on_an_edge_is_caught():
    # M je na sredini dijagonale AC. Donja polovina je podeljena u M, a gornja nije,
    # pa M lezi na ivici trougla ACD, a nije njegovo teme
    M = Point(2, 2)
    points = [A, B, C, D, M]
    triangles = [(A, B, M), (B, C, M), (A, C, D)]
    assert all_points_used(points, triangles)
    assert not no_points_inside(points, triangles)
    assert no_edges_cross(triangles)

    # Kad i gornju polovinu podelimo u M, sve je ispravno
    triangles = [(A, B, M), (B, C, M), (C, D, M), (D, A, M)]
    assert no_points_inside(points, triangles)

def test_overlapping_triangles_are_caught():
    # Dole se trouglovi preklapaju, a gore je rupa, ivice AC i BD se seku.
    points = [A, B, C, D]
    triangles = [(A, B, C), (A, B, D)]
    assert all_points_used(points, triangles)
    assert no_points_inside(points, triangles)
    assert not no_edges_cross(triangles)