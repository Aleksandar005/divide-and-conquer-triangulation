"""Convex hull helpers: moving along a hull and finding bridges"""

from dctri.algorithm.geometry import *

def rightmost_index(hull):
    """Index of the rightmost point of the hull"""
    best = 0
    for i in range(len(hull)):
        if hull[i] > hull[best]:
            best = i

    return best

def next_index(hull, i):
    """Index of the next point (counterclockwise)"""
    return (i + 1) % len(hull)

def previous_index(hull, i):
    """Index of the previos point (clockwise)"""
    return (i - 1) % len(hull)

def lower_bridge(left, right):
    """Indices (a, b) of the lower bridge between two hulls"""
    a = rightmost_index(left)
    b = 0

    moved = True
    while moved:
        moved = False

        while orientation(left[a], right[b], left[previous_index(left, a)]) == RIGHT:
            a = previous_index(left, a)
            moved = True

        while orientation(left[a], right[b], right[next_index(right, b)]) == RIGHT:
            b = next_index(right, b)
            moved = True

    return a, b

def upper_bridge(left, right):
    """Indices (a, b) of the upper bridge between two hulls"""
    a = rightmost_index(left)
    b = 0

    moved = True
    while moved:
        moved = False

        while orientation(left[a], right[b], left[next_index(left, a)]) == LEFT:
            a = next_index(left, a)
            moved = True

        while orientation(left[a], right[b], right[previous_index(right, b)]) == LEFT:
            b = previous_index(right, b)
            moved = True

    return a, b