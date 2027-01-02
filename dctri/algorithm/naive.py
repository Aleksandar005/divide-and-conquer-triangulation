"""Naive triangulation: try every pair of points"""

from dctri.algorithm.geometry import *
from dctri.tools.validation import *

def on_segment(point, a, b):
    """True if the point is on segment ab, between its end (a < b)"""
    return a < point < b and orientation(a, b, point) == COLLINEAR

def can_add_edge(a, b, points, edges):
    """True if segment ab can be added to the edges draws so far"""
    # Na duzi ne sme da lezi neka druga tacka
    for point in points:
        if on_segment(point, a, b):
            return False

    # Duz ne sme da sece nijednu vec dodatu ivicu
    for c, d in edges:
        if segments_cross(a, b, c, d):
            return False

    return True

def naive_edges(points):
    """Edges of a triangulation of sorted points, without duplicates"""
    edges = []
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            a = points[i]
            b = points[j]
            if can_add_edge(a, b, points, edges):
                edges.append((a, b))

    return edges

def edges_to_triangles(points, edges):
    """Triangles whose sides are all in the list od edges"""
    edge_set = set(edges)
    triangles = []
    for a, b in edges:
        for c in points:
            # Uzimamo samo a < b < c, za svaki trougao nadjemo jednom
            if c > b and (a, c) in edge_set and (b, c) in edge_set:
                if orientation(a, b, c) == LEFT:
                    triangle = (a, b, c)
                else:
                    triangle = (a, c, b)

                # Ako je neka tacka unutra, ovo je vise manjih trouglova
                if no_points_inside(points, [triangle]):
                    triangles.append(triangle)

    return triangles

def naive_triangulate(coordinates):
    """List of triangles for any list of (x, y) pairs"""
    points = prepare_points(coordinates)
    edges = naive_edges(points)
    return edges_to_triangles(points, edges)