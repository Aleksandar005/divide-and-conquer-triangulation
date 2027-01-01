"""Generators of point sets used as input for the triangulation"""

import math
import random

from dctri.algorithm.geometry import *

def random_points(n, size = 100, seed = None):
    """n different random points with integer coordinates
    in the square [0, size] x [0, size]"""
    if n > (size + 1) * (size + 1):
        raise ValueError("The square is too small for that many" \
        "different points")

    rng = random.Random(seed)
    coordinates = set()

    while len(coordinates) < n:
        x = rng.randint(0, size)
        y = rng.randint(0, size)
        coordinates.add((x, y))

    return prepare_points(coordinates)

def collinear_points(n, dx = 1, dy = 1):
    """n points on one line: (0, 0), (dx, dy), (2dx, 2dy), ..."""
    coordinates = []
    for i in range(n):
        coordinates.append((i * dx, i * dy))

    return prepare_points(coordinates)

def grid_points(rows, columns, spacing = 10):
    """Points on a regular grid (many points with same x and many 
    collinear triples)"""
    coordinates = []
    for i in range(columns):
        for j in range(rows):
            coordinates.append((i * spacing, j * spacing))

    return prepare_points(coordinates)

def circle_points(n, radius = 1000):
    """n points almost on a circle"""
    coordinates = []
    for i in range(n):
        angle = 2 * math.pi * i / n
        x = round(radius * math.cos(angle))
        y = round(radius * math.sin(angle))

        coordinates.append((x, y))

    return prepare_points(coordinates)