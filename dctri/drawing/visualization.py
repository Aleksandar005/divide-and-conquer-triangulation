"""Drawing of points with matplotlib"""

import matplotlib.pyplot as plt
from dctri.tools.generators import *
from dctri.algorithm.triangulation import *

# Colors for groups from base cases
GROUP_COLORS = ["tab:blue", "tab:orange", "tab:green", "tab:red",
                "tab:purple", "tab:brown", "tab:pink", "tab:olive"]

def draw_points(ax, points, color="black", title=""):
    xs = []
    ys = []
    for point in points:
        xs.append(float(point.x))
        ys.append(float(point.y))

    ax.scatter(xs, ys, color=color, s=15)
    ax.set_title(f"{title} (n = {len(points)})")
    ax.set_aspect("equal")

def draw_split_lines(ax, points, depth=0):
    """Draw a vertical dashed line for every split of the recursion"""
    if len(points) <= 3:
        return

    left, right = split_in_half(points)

    x = float(left[-1].x + right[0].x) / 2

    ys = []
    for point in points:
        ys.append(float(point.y))

    width = 3 / (depth + 1)
    ax.plot([x, x], [min(ys), max(ys)], "--", color="gray", linewidth=width, zorder=0)

    draw_split_lines(ax, left, depth+1)
    draw_split_lines(ax, right, depth + 1)

def draw_base_case(ax, result, color):
    """Draw the triangles and the hull of one base case"""
    for triangle in result.triangles:
        xs = []
        ys = []
        for point in triangle:
            xs.append(float(point.x))
            ys.append(float(point.y))
        ax.fill(xs, ys, color=color, alpha=0.25)

    # Hull
    xs = []
    ys = []
    for point in result.hull + [result.hull[0]]:
        xs.append(float(point.x))
        ys.append(float(point.y))
    ax.plot(xs, ys, color=color, linewidth=1.5)

def draw_division(ax, points, title=""):
    """Draw how the recursion divides the points and what the base cases give"""
    groups = base_groups(points)

    for i in range(len(groups)):
        color = GROUP_COLORS[i % len(GROUP_COLORS)]
        draw_base_case(ax, triangulate_base(groups[i]), color)
        draw_points(ax, groups[i], color)

    draw_split_lines(ax, points)
    ax.set_title(f"{title} (n = {len(points)}, groups = {len(groups)})")

def show_examples(filename=None):
    """Draw one example of every generator and 
    save picture if filename is given"""
    fig, axes = plt.subplots(2, 2, figsize=(9, 9))

    draw_points(axes[0][0], random_points(60, seed=1), "blue", "random")
    draw_points(axes[0][1], collinear_points(10, 2, 1), "red", "collinear")
    draw_points(axes[1][0], grid_points(5, 6), "green", "grid")
    draw_points(axes[1][1], circle_points(24), "purple", "circle")

    fig.tight_layout()

    if filename is not None:
        fig.savefig(filename)
    plt.show()

def show_division(filename=None):
    """Draw the division into base cases for two examples"""
    fig, axes = plt.subplots(1, 2, figsize=(12, 6))

    draw_division(axes[0], random_points(22, seed=3), "random")
    draw_division(axes[1], grid_points(4, 5), "grid")

    fig.tight_layout()
    if filename is not None:
        fig.savefig(filename)

    plt.show()

def draw_triangulation(ax, result, points, title=""):
    """Draw all triangles, the hull and the points"""
    for triangle in result.triangles:
        xs = []
        ys = []
        for point in triangle:
            xs.append(float(point.x))
            ys.append(float(point.y))
        ax.fill(xs, ys, facecolor="lightblue", edgecolor="tab:blue", linewidth=0.8)

    if len(result.hull) > 0:
        xs = []
        ys = []
        for point in result.hull + [result.hull[0]]:
            xs.append(float(point.x))
            ys.append(float(point.y))
        ax.plot(xs, ys, color="tab:red", linewidth=2)

    draw_points(ax, points)
    ax.set_title(f"{title} (n = {len(points)}, triangles = {len(result.triangles)})")

def show_triangulation(filename=None):
    """Draw the complete triangulation for four examples"""
    fig, axes = plt.subplots(2, 2, figsize=(11, 11))

    points = random_points(60, seed=1)
    draw_triangulation(axes[0][0], triangulate(points), points, "random")
    points = collinear_points(10, 2, 1)
    draw_triangulation(axes[0][1], triangulate(points), points, "collinear")
    points = grid_points(5, 6)
    draw_triangulation(axes[1][0], triangulate(points), points, "grid")
    points = circle_points(24)
    draw_triangulation(axes[1][1], triangulate(points), points, "circle")

    fig.tight_layout()
    if filename is not None:
        fig.savefig(filename)
    plt.show()

if __name__ == "__main__":
    show_triangulation("docs/triangulation.png")