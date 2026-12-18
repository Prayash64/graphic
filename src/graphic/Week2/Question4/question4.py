
import sys
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
WIDTH = 900
HEIGHT = 600
def plot_pixel(x, y):
    glVertex2i(int(x), int(y))

def bresenham_line(x1, y1, x2, y2):

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    err = dx - dy

    glBegin(GL_POINTS)

    while True:
        plot_pixel(x1, y1)

        if x1 == x2 and y1 == y2:
            break

        e2 = 2 * err

        if e2 > -dy:
            err -= dy
            x1 += sx

        if e2 < dx:
            err += dx
            y1 += sy

    glEnd()

def dda_line(x1, y1, x2, y2):

    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))

    if steps == 0:
        glBegin(GL_POINTS)
        plot_pixel(x1, y1)
        glEnd()
        return

    x_increment = dx / steps
    y_increment = dy / steps

    x = x1
    y = y1

    glBegin(GL_POINTS)

    for i in range(steps + 1):
        plot_pixel(round(x), round(y))

        x += x_increment
        y += y_increment

    glEnd()

def plot_circle_points(xc, yc, x, y):

    points = [
        (xc + x, yc + y),
        (xc - x, yc + y),
        (xc + x, yc - y),
        (xc - x, yc - y),
        (xc + y, yc + x),
        (xc - y, yc + x),
        (xc + y, yc - x),
        (xc - y, yc - x)
    ]

    for px, py in points:
        plot_pixel(px, py)


def midpoint_circle(xc, yc, radius):

    x = 0
    y = radius

    p = 1 - radius

    glBegin(GL_POINTS)

    while x <= y:

        plot_circle_points(xc, yc, x, y)

        x += 1

        if p < 0:
            p += 2 * x + 1

        else:
            y -= 1
            p += 2 * (x - y) + 1

    glEnd()

def draw_bresenham(x1, y1, x2, y2, thickness=12):

    glPointSize(thickness)
    bresenham_line(x1, y1, x2, y2)


def draw_dda(x1, y1, x2, y2, thickness=12):

    glPointSize(thickness)
    dda_line(x1, y1, x2, y2)
def display():

    glClear(GL_COLOR_BUFFER_BIT)

    glColor3f(0.0, 0.0, 0.0)

    glPointSize(4)

    midpoint_circle(200, 180, 145)
    midpoint_circle(200, 180, 141)
    midpoint_circle(200, 180, 137)

    midpoint_circle(680, 180, 145)
    midpoint_circle(680, 180, 141)
    midpoint_circle(680, 180, 137)

    draw_bresenham(300, 400, 420, 180)

    draw_bresenham(420, 180, 600, 400)

    draw_bresenham(300, 400, 200, 180)

    draw_bresenham(200, 180, 420, 180)
    draw_bresenham(300, 400, 600, 400)

    draw_dda(600, 400, 680, 180)

    draw_dda(300, 400, 330, 480, 10)

    draw_dda(300, 480, 355, 460, 12)

    draw_dda(355, 460, 330, 405, 12)

    draw_dda(600, 400, 620, 465, 12)
    draw_dda(620, 465, 570, 465, 12)

    draw_dda(620, 465, 650, 445, 12)
    draw_dda(650, 445, 655, 415, 12)
    draw_dda(655, 415, 635, 400, 12)

    glFlush()

def init():

    glClearColor(1.0, 1.0, 1.0, 1.0)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    gluOrtho2D(0, WIDTH, 0, HEIGHT)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

def main():

    glutInit(sys.argv)

    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)

    glutInitWindowSize(WIDTH, HEIGHT)

    glutInitWindowPosition(100, 100)

    glutCreateWindow(b"Bicycle Drawing - BLA, DDA and Midpoint Circle")

    init()

    glutDisplayFunc(display)

    glutMainLoop()


if __name__ == "__main__":
    main()
