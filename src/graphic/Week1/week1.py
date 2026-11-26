import sys
from OpenGL.GL import (
    GL_COLOR_BUFFER_BIT,
    GL_POLYGON,
    glBegin,
    glClear,
    glClearColor,
    glColor3f,
    glEnd,
    glFlush,
    glVertex2f,
)
from OpenGL.GLUT import (
    GLUT_RGB,
    GLUT_SINGLE,
    glutCreateWindow,
    glutDisplayFunc,
    glutInit,
    glutInitDisplayMode,
    glutInitWindowPosition,
    glutInitWindowSize,
    glutMainLoop,
)


def draw_rect(x1, y1, x2, y2):
    """Draw a filled axis-aligned rectangle using GL_POLYGON."""
    glBegin(GL_POLYGON)
    glVertex2f(x1, y1)
    glVertex2f(x2, y1)
    glVertex2f(x2, y2)
    glVertex2f(x1, y2)
    glEnd()


def draw_quad(p1, p2, p3, p4):
    """Draw a filled convex 4-point polygon using GL_POLYGON."""
    glBegin(GL_POLYGON)
    glVertex2f(*p1)
    glVertex2f(*p2)
    glVertex2f(*p3)
    glVertex2f(*p4)
    glEnd()


def draw_p(x, y, w=0.18, h=0.44, t=0.032):
    mid_y = y + h * 0.52
    draw_rect(x, y, x + t, y + h)
    draw_rect(x, y + h - t, x + w, y + h)
    draw_rect(x, mid_y, x + w, mid_y + t)
    draw_rect(x + w - t, mid_y, x + w, y + h)


def draw_r(x, y, w=0.18, h=0.44, t=0.032):
    mid_y = y + h * 0.52
    draw_rect(x, y, x + t, y + h)
    draw_rect(x, y + h - t, x + w, y + h)
    draw_rect(x, mid_y, x + w, mid_y + t)
    draw_rect(x + w - t, mid_y, x + w, y + h)
    draw_quad(
        (x + w * 0.45, mid_y),
        (x + w * 0.45 + t, mid_y),
        (x + w, y),
        (x + w - t, y),
    )


def draw_a(x, y, w=0.20, h=0.44, t=0.032):
    apex_x = x + w * 0.5
    top_y = y + h
    draw_quad(
        (x, y),
        (x + t, y),
        (apex_x + t * 0.5, top_y),
        (apex_x - t * 0.5, top_y),
    )
    draw_quad(
        (x + w - t, y),
        (x + w, y),
        (apex_x + t * 0.5, top_y),
        (apex_x - t * 0.5, top_y),
    )
    bar_y = y + h * 0.36
    draw_rect(x + w * 0.22, bar_y, x + w * 0.78, bar_y + t)


def draw_y(x, y, w=0.19, h=0.44, t=0.032):
    mid_x = x + w * 0.5
    split_y = y + h * 0.48
    draw_quad(
        (x, y + h),
        (x + t, y + h),
        (mid_x + t * 0.5, split_y),
        (mid_x - t * 0.5, split_y),
    )
    draw_quad(
        (x + w - t, y + h),
        (x + w, y + h),
        (mid_x + t * 0.5, split_y),
        (mid_x - t * 0.5, split_y),
    )
    draw_rect(mid_x - t * 0.5, y, mid_x + t * 0.5, split_y + t * 0.3)


def draw_s(x, y, w=0.18, h=0.44, t=0.032):
    mid_y = y + h * 0.5 - t * 0.5
    draw_rect(x, y + h - t, x + w, y + h)
    draw_rect(x, mid_y, x + w, mid_y + t)
    draw_rect(x, y, x + w, y + t)
    draw_rect(x, mid_y, x + t, y + h)
    draw_rect(x + w - t, y, x + w, mid_y + t)


def draw_h(x, y, w=0.18, h=0.44, t=0.032):
    draw_rect(x, y, x + t, y + h)
    draw_rect(x + w - t, y, x + w, y + h)
    bar_y = y + h * 0.5 - t * 0.5
    draw_rect(x, bar_y, x + w, bar_y + t)


def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glColor3f(1.0, 0.72, 0.15)

    y_base = -0.22
    draw_p(-0.92, y_base)
    draw_r(-0.68, y_base)
    draw_a(-0.44, y_base)
    draw_y(-0.18, y_base)
    draw_a(0.07, y_base)
    draw_s(0.33, y_base)
    draw_h(0.57, y_base)

    glFlush()


def main():
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(980, 360)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"PRAYASH - GL_POLYGON")
    glClearColor(0.08, 0.09, 0.12, 1.0)
    glutDisplayFunc(display)
    glutMainLoop()


if __name__ == "__main__":
    main()