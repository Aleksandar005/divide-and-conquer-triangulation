"""Measuring how long both algorithms take"""

import time

from dctri.algorithm.naive import *
from dctri.algorithm.triangulation import *
from dctri.tools.generators import *

NAIVE_SIZES = [50, 100, 200, 400]
FAST_SIZES = [50, 100, 200, 400, 1000, 10000, 100000]

def measure_time(algorithm, points):
    """Number of seconds that the algorithm needs for these points"""
    start = time.perf_counter()
    algorithm(points)
    end = time.perf_counter()

    return end - start

def measure_sizes(algorithm, sizes):
    """Running times for random point sets of the given sizes"""
    times = []
    for n in sizes:
        # Isti seed za isto n, pa oba algoritma dobijaju iste tacke
        points = random_points(n, size=1000000, seed=n)
        seconds = measure_time(algorithm, points)
        print(n, round(seconds, 4))
        times.append(seconds)

    return times

if __name__ == "__main__":
    print("Divide and conquer")
    measure_sizes(triangulate, FAST_SIZES)
    print("Naive")
    measure_sizes(naive_triangulate, NAIVE_SIZES)