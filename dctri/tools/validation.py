"""Check that a triangulation is correct"""

from dctri.algorithm.geometry import *

def all_points_used(points, triangles):
    """True if every point is a vertex of at least one triangle"""
    # Skupimo temena svih trouglova. Skup tj. set sam izbacuje ponavljanja.
    used = set()
    for a, b, c in triangles:
        used.add(a)
        used.add(b)
        used.add(c)

    for point in points:
        if point not in used:
            return False

    return True

def point_in_triangle(point, triangle):
    """True if the point is inside the counterclockwise triangle or on its edge"""
    a, b, c = triangle
    # Obilazimo trougao a->b->c->a. Cim je tacka desno od neke stranice, ona je van trougal.
    if orientation(a, b, point) == RIGHT:
        return False
    if orientation(b, c, point) == RIGHT:
        return False
    if orientation(c, a, point) == RIGHT:
        return False

    return True

def no_points_inside(points, triangles):
    """True if no triangle contains a point that is not its vertex"""
    for triangle in triangles:
        for point in points:
            # Temena preskacemo jer ona uvek leze na svom trougu
            if point not in triangle and point_in_triangle(point, triangle):
                return False

    return True

def segments_cross(a, b, c, d):
    """True if segments ab and cd cross at a point inside both of them"""
    # c i d moraju biti sa razlicitih strana prave ab, jedna levo, druga desno
    # Tada je proizvod orijentacija 1 * (-1) = -1
    if orientation(a, b, c) * orientation(a, b, d) != -1:
        return False

    # Isto vazi i obrnuto, a i b moraju biti sa razlicitih strana prave cd
    if orientation(c, d, a) * orientation(c, d, b) != -1:
        return False

    return True

def get_edges(triangles):
    """List of all edges, each one only once"""
    edges = set()
    for a, b, c in triangles:
        for p, q in [(a, b), (b, c), (c, a)]:
            # Ivica pq je ista kao qp, pa manju tacku uvek pisem prvu
            edges.add((min(p, q), max(p, q)))

    return list(edges)

def no_edges_cross(triangles):
    """True if no two edges cross each other"""
    edges = get_edges(triangles)
    for i in range(len(edges)):
        for j in range(i+1, len(edges)):
            a, b = edges[i]
            c, d = edges[j]
            if segments_cross(a, b, c, d):
                return False

    return True

