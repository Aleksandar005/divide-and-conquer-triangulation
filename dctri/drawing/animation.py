"""Animation of the algorithm, step by step"""

from dctri.tools.generators import *
from dctri.algorithm.triangulation import *
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Button

TITLES = {"split": "Split into left and right half",
          "base": "Base case",
          "lower": "Lower bridge",
          "upper": "Upper bridge",
          "triangle": "New triangle",
          "merged": "Merged, new hull"}

def picture_after(steps, last):
    """Everything that is on the picture after steps[0], ..., steps[last]"""
    triangles = []
    hulls = []
    bridges = []

    for step in steps[:last + 1]:
        if step.kind == "base":
            triangles = triangles + step.data.triangles
            hulls.append(step.data.hull)
        elif step.kind == "lower" or step.kind == "upper":
            bridges.append(step.data)
        elif step.kind == "triangle":
            triangles.append(step.data)
        elif step.kind == "merged":
            # The new hull replaces the last two hulls
            hulls.pop()
            hulls.pop()
            hulls.append(step.data)
            bridges = []


    return triangles, hulls, bridges

def get_xy(points):
    """Two lists for matplotlib, all x and all y coordinates"""
    xs = []
    ys = []
    for point in points:
        xs.append(float(point.x))
        ys.append(float(point.y))

    return xs, ys

def draw_split(ax, left, right):
    """Color the two halves and draw a dashed line between them"""
    xs, ys = get_xy(left)
    ax.scatter(xs, ys, color="tab:orange", s=50, zorder=4)
    xs, ys = get_xy(right)
    ax.scatter(xs, ys, color="tab:purple", s=50, zorder=4)

    x = float(left[-1].x + right[0].x) / 2
    xs, ys = get_xy(left + right)
    ax.plot([x, x], [min(ys), max(ys)], "--", color="gray")

def draw_step(ax, points, steps, last):
    """Draw the picture after steps[last]"""
    ax.clear()
    step = steps[last]
    triangles, hulls, bridges = picture_after(steps, last)

    for triangle in triangles:
        xs, ys = get_xy(triangle)
        ax.fill(xs, ys, facecolor="lightblue", edgecolor="tab:blue", linewidth=0.8)

    if step.kind == "triangle":
        xs, ys = get_xy(step.data)
        ax.fill(xs, ys, facecolor="gold", edgecolor="tab:blue", linewidth=0.8)

    for hull in hulls:
        xs, ys = get_xy(hull + [hull[0]])
        ax.plot(xs, ys, color="tab:red", linewidth=2)

    for bridge in bridges:
        xs, ys = get_xy(bridge)
        ax.plot(xs, ys, color="tab:green", linewidth=3)

    xs, ys = get_xy(points)
    ax.scatter(xs, ys, color="black", s=20, zorder=3)

    if step.kind == "split":
        draw_split(ax, step.data[0], step.data[1])

    ax.set_title(f"{last + 1}/{len(steps)}: {TITLES[step.kind]}")
    ax.set_aspect("equal")

def make_animation(points):
    """Run the algorithm and prepare one picture for every step"""
    steps = []
    triangulate(points, steps)

    fig, ax = plt.subplots(figsize=(7, 7))

    def draw_frame(last):
        draw_step(ax, points, steps, last)

    # The last picture is shown a few more times, as a pause at the end
    frames = list(range(len(steps))) + [len(steps) - 1] * 4

    return FuncAnimation(fig, draw_frame, frames=frames, interval=1000)

def show_animation(points):
    """Open a window with the animation and two buttons"""
    steps = []
    triangulate(points, steps)
    state = {"last": 0, "playing": True}

    fig, ax = plt.subplots(figsize=(7, 7.5))
    fig.subplots_adjust(bottom=0.15)
    play_button = Button(fig.add_axes([0.3, 0.03, 0.18, 0.06]), "Pause")
    next_button = Button(fig.add_axes([0.52, 0.03, 0.18, 0.06]), "Next step")

    def set_playing(playing):
        state["playing"] = playing
        if playing:
            play_button.label.set_text("Pause")
        else:
            play_button.label.set_text("Play")
        fig.canvas.draw_idle()

    def go_to_next():
        # After the last step we start again from the first one
        state["last"] = (state["last"] + 1) % len(steps)
        draw_step(ax, points, steps, state["last"])
        fig.canvas.draw_idle()

    def on_timer():
        if state["playing"]:
            go_to_next()
            if state["last"] == len(steps) - 1:
                set_playing(False)

    def on_play(event):
        set_playing(not state["playing"])

    def on_next(event):
        set_playing(False)
        go_to_next()

    play_button.on_clicked(on_play)
    next_button.on_clicked(on_next)

    timer = fig.canvas.new_timer(interval=1000)
    timer.add_callback(on_timer)
    timer.start()

    draw_step(ax, points, steps, 0)
    plt.show()
    

def save_animation(points, filename):
    """Save the animation as a GIF"""
    animation = make_animation(points)
    animation.save(filename, writer="pillow")
    plt.close()


if __name__ == "__main__":
    points = random_points(12, seed=1122)
    save_animation(points, "docs/animation.gif")
    show_animation(points)