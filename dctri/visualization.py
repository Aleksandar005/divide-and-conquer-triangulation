"""Drawing of points with matplotlib"""

import matplotlib.pyplot as plt
from dctri.generators import *

def draw_points(ax, points, color="black", title=""):
    xs = []
    ys = []
    for point in points:
        xs.append(float(point.x))
        ys.append(float(point.y))

    ax.scatter(xs, ys, color=color, s=15)
    ax.set_title(f"{title} (n = {len(points)})")
    ax.set_aspect("equal")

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

if __name__ == "__main__":
    show_examples("docs/points.png")