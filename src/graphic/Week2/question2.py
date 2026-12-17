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


def draw_bresenham_normalized(x1, y1, x2, y2, width=WIDTH, height=HEIGHT):
    """
    Draws a line between normalized coordinates (x1, y1) and (x2, y2)
    using Bresenham's algorithm for both |m| < 1 and |m| >= 1.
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
        WIDTH, HEIGHT, "Bresenham Line Drawing Algorithm (Normalized)", None, None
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
        draw_bresenham_normalized(-0.8, -0.3, 0.8, 0.3)


        glColor3f(0.3, 0.85, 0.95)
        draw_bresenham_normalized(0.7, -0.5, -0.7, -0.1)

        glColor3f(1.0, 0.8, 0.3)
        draw_bresenham_normalized(-0.4, -0.8, -0.1, 0.8)

        glColor3f(0.95, 0.4, 0.4)
        draw_bresenham_normalized(0.2, 0.85, 0.4, -0.85)

    
        glColor3f(0.4, 0.6, 1.0)
        draw_bresenham_normalized(-0.7, 0.6, 0.7, 0.6)

        glColor3f(0.9, 0.4, 0.9)
        draw_bresenham_normalized(0.65, -0.7, 0.65, 0.7)

        glfw.swap_buffers(window)
        glfw.poll_events()

    glfw.terminate()


if __name__ == "__main__":
    main()