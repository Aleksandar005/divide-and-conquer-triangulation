# divide-and-conquer-triangulation
Triangulation of a planar point set using divide and conquer in O(n log n), with step-by-step animation

## Project structure

- `dctri/algorithm/` - exact geometry, hull bridges and the triangulation itself
- `dctri/tools/` - point generators and checks of the result
- `dctri/drawing/` - pictures and the step-by-step animation
- `tests/` - tests, one file for each module
- `docs/` - saved pictures and the animation

## How to run

    pip install -r requirements.txt
    python3 -m pytest
    python3 -m dctri.drawing.visualization
    python3 -m dctri.drawing.animation
