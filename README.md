# Divide-and-conquer triangulation

Triangulation of a planar point set in O(n log n) time, with a step-by-step animation. Written in Python as a project for the Geometric Algorithms course.

<img src="docs/animation.gif" alt="Animation of the algorithm" width="500">

## The problem

We are given n points in the plane. A triangulation divides their convex hull into triangles so that:

- the corners of the triangles are the given points
- the triangles do not overlap
- every point is used

The program finds one correct triangulation, not necessarily the Delaunay one. If h points lie on the edge of the hull, there are always 2n-h-2 triangles (when the points are not all on one line).

<img src="docs/triangulation.png" alt="Triangulations of four point sets" width="600">

## How it works

1. **Prepare.** Sort the points from left to right and remove duplicates.
2. **Divide.** Split the points into a left and a right half, until only 2 or 3 points are left.
3. **Conquer.** Two points give a segment, three points give one triangle (or a segment if they are on one line).
4. **Merge.** Find the lower and the upper bridge, the two segments that touch both hulls from below and from above. Start from the lower bridge and add triangles between the hulls until the upper bridge is reached.

<img src="docs/division.png" alt="Division into base cases" width="700">

Merging only walks along the two hulls, so it takes O(n) time. This gives T(n) = 2T(n/2) + O(n), which is O(n log n). The sorting at the beginning is also O(n log n).

Coordinates are stored as whole numbers or fractions, so the orientation test is exact and there are no rounding errors.

## Running time

The naive algorithm tries every pair of points and keeps a segment if it does not cross the ones that are already there. It is O(n^3). For 400 points it needs about 8 seconds, while divide and conquer needs about a thousandth of a second. For 100,000 points divide and conquer needs about 0.3 seconds.

<img src="docs/benchmark.png" alt="Running times of both algorithms" width="700">

## How to run

You need Python 3.12 or newer. On Mac or Linux:

```
git clone https://github.com/Aleksandar005/divide-and-conquer-triangulation.git
cd divide-and-conquer-triangulation
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run these commands from the main folder of the project:

| Command | What it does |
| --- | --- |
| `python3 -m dctri.drawing.animation` | animation with Pause and Next step buttons |
| `python3 -m dctri.drawing.visualization` | finished triangulations of four point sets |
| `python3 -m dctri.drawing.chart` | measures both algorithms and draws the chart |
| `python3 -m pytest` | all tests |

The first three commands also save their picture in `docs/`.

To triangulate your own points:
```python
from dctri.algorithm.triangulation import triangulate
result = triangulate([(0, 0), (4, 0), (4, 4), (0, 4), (2, 1)])
print(len(result.triangles))  # 4
print(len(result.hull))       # 4
```

## Project structure

- `dctri/algorithm/` - exact geometry, hull bridges, the triangulation and the naive algorithm
- `dctri/tools/` - point generators, checks of the result and time measuring
- `dctri/drawing/` - pictures, the animation and the running time chart
- `tests/` - tests, one file for each tested module
- `docs/` - saved pictures and the animation

## Tests
The tests check that the triangles do not overlap, that no point is skipped and that the number of triangles is right. They do this on random points and on difficult cases: points on one line, grids, duplicates and very small inputs. Both algorithms are also compared with each other.
