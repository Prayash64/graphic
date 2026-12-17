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


def draw_line_bla(x1, y1, x2, y2, width=WIDTH, height=HEIGHT):
    """
    Draws a line between normalized coordinates (x1, y1) and (x2, y2)
    using Bresenham's Line Algorithm (handles both |m| < 1 and |m| >= 1).
    """
    px1, py1 = norm_to_pixel(x1, y1, width, height)
    px2, py2 = norm_to_pixel(x2, y2, width, height)

    dx = abs(px2 - px1)
    dy = abs(py2 - py1)
    sx = 1 if px2 >= px1 else -1
    sy = 1 if py2 >= py1 else -1

    x, y = px1, py1

    glBegin(GL_POINTS)
    if dx >= dy:
        p = 2 * dy - dx
        for _ in range(dx + 1):
            nx, ny = pixel_to_norm(x, y, width, height)
            glVertex2f(nx, ny)
            if p >= 0:
                y += sy
                p += 2 * (dy - dx)
            else:
                p += 2 * dy
            x += sx
    else:
        p = 2 * dx - dy
        for _ in range(dy + 1):
            nx, ny = pixel_to_norm(x, y, width, height)
            glVertex2f(nx, ny)
            if p >= 0:
                x += sx
                p += 2 * (dx - dy)
            else:
                p += 2 * dx
            y += sy
    glEnd()


def draw_histogram(data):
    """Draws a histogram for the given list of non-negative values using BLA."""
    if not data:
        return

    x_min, x_max = -0.8, 0.85
    y_min, y_max = -0.75, 0.8

    max_val = max(data)
    num_bars = len(data)
    slot_width = (x_max - x_min) / num_bars
    gap = slot_width * 0.2
    bar_width = slot_width - gap

    glColor3f(0.85, 0.85, 0.9)
    draw_line_bla(x_min, y_min, x_max, y_min)  
    draw_line_bla(x_min, y_min, x_min, y_max)  

    num_ticks = 5
    for i in range(1, num_ticks + 1):
        ty = y_min + (i / num_ticks) * (y_max - y_min)
        draw_line_bla(x_min - 0.025, ty, x_min, ty)

    colors = [
        (0.30, 0.85, 0.55),
        (0.30, 0.70, 0.95),
        (0.95, 0.75, 0.30),
        (0.95, 0.45, 0.45),
        (0.75, 0.50, 0.95),
    ]

    for i, value in enumerate(data):
        x_left = x_min + i * slot_width + gap / 2.0
        x_right = x_left + bar_width
        bar_height = (value / max_val) * (y_max - y_min) if max_val > 0 else 0.0
        y_top = y_min + bar_height

        glColor3f(*colors[i % len(colors)])
        draw_line_bla(x_left, y_min, x_left, y_top)    
        draw_line_bla(x_left, y_top, x_right, y_top)   
        draw_line_bla(x_right, y_top, x_right, y_min)  


def main():
    data = [15, 42, 28, 60, 35, 75, 50, 20]

    if not glfw.init():
        raise RuntimeError("Failed to initialize GLFW")

    window = glfw.create_window(
        WIDTH, HEIGHT, "Histogram using Bresenham Line Algorithm (Normalized)", None, None
    )
    if not window:
        glfw.terminate()
        raise RuntimeError("Failed to create GLFW window")

    glfw.make_context_current(window)
    glClearColor(0.08, 0.08, 0.12, 1.0)
    glPointSize(2.0)

    while not glfw.window_should_close(window):
        glClear(GL_COLOR_BUFFER_BIT)
        draw_histogram(data)
        glfw.swap_buffers(window)
        glfw.poll_events()

    glfw.terminate()


if __name__ == "__main__":
    main()