import glfw
from OpenGL.GL import (
    glClear,
    glClearColor,
    glColor3f,
    glBegin,
    glEnd,
    glVertex2f,
    glPointSize,
    GL_COLOR_BUFFER_BIT,
    GL_POINTS,
    GL_LINES,
)

WIDTH, HEIGHT = 800, 600


def norm_to_pixel(x, y, width=WIDTH, height=HEIGHT):
    """Converts normalized coordinates [-1.0, 1.0] to integer pixel coordinates."""
    px = round((x + 1.0) * 0.5 * (width - 1))
    py = round((y + 1.0) * 0.5 * (height - 1))
    return px, py


def pixel_to_norm(px, py, width=WIDTH, height=HEIGHT):
    """Converts integer pixel coordinates back to normalized coordinates [-1.0, 1.0]."""
    x = (2.0 * px / (width - 1)) - 1.0
    y = (2.0 * py / (height - 1)) - 1.0
    return x, y


def plot_octant_points(xc, yc, x, y, width=WIDTH, height=HEIGHT):
    """Plots the 8 symmetric points of the circle in normalized coordinates."""
    symmetric_points = [
        (xc + x, yc + y),
        (xc - x, yc + y),
        (xc + x, yc - y),
        (xc - x, yc - y),
        (xc + y, yc + x),
        (xc - y, yc + x),
        (xc + y, yc - x),
        (xc - y, yc - x),
    ]
    for px, py in symmetric_points:
        nx, ny = pixel_to_norm(px, py, width, height)
        glVertex2f(nx, ny)


def draw_midpoint_circle_normalized(xc_norm, yc_norm, r_norm, width=WIDTH, height=HEIGHT):
    """
    Draws a circle centered at normalized coordinates (xc_norm, yc_norm)
    with normalized radius r_norm using the Midpoint Circle Algorithm.
    """
    xc, yc = norm_to_pixel(xc_norm, yc_norm, width, height)

    r = round(r_norm * 0.5 * min(width, height))

    if r <= 0:
        nx, ny = pixel_to_norm(xc, yc, width, height)
        glBegin(GL_POINTS)
        glVertex2f(nx, ny)
        glEnd()
        return

    x = 0
    y = r
    p = 1 - r

    glBegin(GL_POINTS)
    while x <= y:
        plot_octant_points(xc, yc, x, y, width, height)
        x += 1
        if p < 0:
            p += 2 * x + 1
        else:
            y -= 1
            p += 2 * (x - y) + 1
    glEnd()


def draw_axes():
    """Draws X and Y reference axes across the center (0, 0)."""
    glColor3f(0.35, 0.35, 0.4)
    glBegin(GL_LINES)
    glVertex2f(-1.0, 0.0)
    glVertex2f(1.0, 0.0)
    glVertex2f(0.0, -1.0)
    glVertex2f(0.0, 1.0)
    glEnd()


def main():
    if not glfw.init():
        raise RuntimeError("Failed to initialize GLFW")

    window = glfw.create_window(
        WIDTH, HEIGHT, "Midpoint Circle Drawing Algorithm (Normalized)", None, None
    )
    if not window:
        glfw.terminate()
        raise RuntimeError("Failed to create GLFW window")

    glfw.make_context_current(window)
    glClearColor(0.08, 0.08, 0.12, 1.0)
    glPointSize(2.0)

    while not glfw.window_should_close(window):
        glClear(GL_COLOR_BUFFER_BIT)
        draw_axes()

        glColor3f(0.3, 0.9, 0.5)
        draw_midpoint_circle_normalized(0.0, 0.0, 0.6)

        glColor3f(0.3, 0.85, 0.95)
        draw_midpoint_circle_normalized(0.0, 0.0, 0.3)

        glColor3f(1.0, 0.8, 0.3)
        draw_midpoint_circle_normalized(-0.5, 0.45, 0.25)

        glColor3f(0.95, 0.4, 0.4)
        draw_midpoint_circle_normalized(0.5, -0.45, 0.35)

        glfw.swap_buffers(window)
        glfw.poll_events()

    glfw.terminate()


if __name__ == "__main__":
    main()