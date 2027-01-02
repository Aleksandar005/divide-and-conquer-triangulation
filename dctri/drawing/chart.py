"""Chart of the running times of both algorithms"""

import math
import sys

import matplotlib.pyplot as plt
from dctri.tools.benchmark import *

def n_log_n(n):
    return n * math.log2(n)

def n_cubed(n):
    return n * n * n

def draw_guide(ax, sizes, times, formula, name):
    """Dashed curve c * formula(n) that starts at the first measured point"""
    c = times[0] / formula(sizes[0])
    values = []
    for n in sizes:
        values.append(c * formula(n))

    ax.plot(sizes, values, color="gray", linestyle="--", linewidth=1)
    # Natpis malo levo od kraja krive
    ax.annotate(name, (sizes[-1], values[-1]), xytext=(-12, 0), textcoords="offset points", ha="right", color="dimgray")

def show_benchmark(filename):
    """Measure both algorithms and draw the times"""
    fast_times = measure_sizes(triangulate, FAST_SIZES)
    naive_times = measure_sizes(naive_triangulate, NAIVE_SIZES)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(NAIVE_SIZES, naive_times, color="tab:orange", marker="o", label="Naive")
    ax.plot(FAST_SIZES, fast_times, color="tab:blue", marker="o", label="Divide and conquer")
    draw_guide(ax, NAIVE_SIZES, naive_times, n_cubed, "n^3")
    draw_guide(ax, FAST_SIZES, fast_times, n_log_n, "n log n")

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Number of points")
    ax.set_ylabel("Time (seconds)")
    ax.set_title("Running time on random points")
    ax.grid(alpha=0.3)
    ax.legend(loc="lower right")

    fig.savefig(filename, dpi=150)
    plt.show()

if __name__ == "__main__":
    show_benchmark("docs/benchmark.png")