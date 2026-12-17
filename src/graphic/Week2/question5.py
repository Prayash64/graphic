import math
import glfw
from OpenGL.GL import (
    glClear,
    glClearColor,
    glColor3f,
    glBegin,
    glEnd,
    glVertex2f,
    glLineWidth,
    GL_COLOR_BUFFER_BIT,
    GL_TRIANGLE_FAN,
    GL_LINE_LOOP,
)

WIDTH, HEIGHT = 800, 600


def draw_pie_chart(data, colors, radius=0.65, segments_per_circle=120):
    """
    Draws a circular pie chart in normalized coordinates [-1.0, 1.0]
    using OpenGL GL_TRIANGLE_FAN.
    """
    total = sum(data)
    if total <= 0:
        return

    aspect = HEIGHT / WIDTH
    rx = radius * aspect
    ry = radius

    start_angle = 0.0

    for i, value in enumerate(data):
        if value <= 0:
            continue

        slice_angle = (value / total) * 2.0 * math.pi
        end_angle = start_angle + slice_angle
        segments = max(8, int(segments_per_circle * (value / total)))

        glColor3f(*colors[i % len(colors)])
        glBegin(GL_TRIANGLE_FAN)
        glVertex2f(0.0, 0.0)  
        for step in range(segments + 1):
            theta = start_angle + (step / segments) * slice_angle
            x = rx * math.cos(theta)
            y = ry * math.sin(theta)
            glVertex2f(x, y)
        glEnd()

        glColor3f(0.08, 0.08, 0.12)
        glLineWidth(2.0)
        glBegin(GL_LINE_LOOP)
        glVertex2f(0.0, 0.0)
        for step in range(segments + 1):
            theta = start_angle + (step / segments) * slice_angle
            x = rx * math.cos(theta)
            y = ry * math.sin(theta)
            glVertex2f(x, y)
        glEnd()

        start_angle = end_angle


def main():
    data = [30, 20, 15, 25, 10]
    colors = [
        (0.30, 0.85, 0.55), 
        (0.30, 0.70, 0.95),  
        (0.95, 0.75, 0.30),  
        (0.95, 0.45, 0.45),  
        (0.75, 0.50, 0.95),  
    ]

    if not glfw.init():
        raise RuntimeError("Failed to initialize GLFW")

    window = glfw.create_window(
        WIDTH, HEIGHT, "Pie Chart using OpenGL", None, None
    )
    if not window:
        glfw.terminate()
        raise RuntimeError("Failed to create GLFW window")

    glfw.make_context_current(window)
    glClearColor(0.08, 0.08, 0.12, 1.0)

    while not glfw.window_should_close(window):
        glClear(GL_COLOR_BUFFER_BIT)
        draw_pie_chart(data, colors)
        glfw.swap_buffers(window)
        glfw.poll_events()

    glfw.terminate()


if __name__ == "__main__":
    main()