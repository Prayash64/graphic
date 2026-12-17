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


def draw_dda_normalized(x1, y1, x2, y2, width=WIDTH, height=HEIGHT):
    """
    Draws a line between normalized coordinates (x1, y1) and (x2, y2)
    in the range [-1.0, 1.0] using the DDA algorithm.
    """
    dx = x2 - x1
    dy = y2 - y1

    steps_x = abs(dx) * (width / 2.0)
    steps_y = abs(dy) * (height / 2.0)
    steps = int(max(steps_x, steps_y))

    if steps == 0:
        glBegin(GL_POINTS)
        glVertex2f(x1, y1)
        glEnd()
        return

    x_inc = dx / steps
    y_inc = dy / steps

    x = x1
    y = y1

    glBegin(GL_POINTS)
    for _ in range(steps + 1):
        glVertex2f(x, y)
        x += x_inc
        y += y_inc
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

    window = glfw.create_window(WIDTH, HEIGHT, "DDA Line Drawing Algorithm (Normalized)", None, None)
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
        draw_dda_normalized(-0.8, -0.4, 0.8, 0.4)

        glColor3f(0.95, 0.4, 0.4)  
        draw_dda_normalized(-0.2, 0.85, 0.2, -0.85)

        glColor3f(0.4, 0.7, 1.0)   
        draw_dda_normalized(-0.7, 0.6, 0.7, 0.6)

        glColor3f(1.0, 0.8, 0.3)   
        draw_dda_normalized(0.5, -0.7, 0.5, 0.7)

        glfw.swap_buffers(window)
        glfw.poll_events()

    glfw.terminate()


if __name__ == "__main__":
    main()