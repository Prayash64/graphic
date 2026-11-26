import sys
from OpenGL.GL import (
    GL_COLOR_BUFFER_BIT,
    GL_LINES,
    glBegin,
    glClear,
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


def display():
    glClear(GL_COLOR_BUFFER_BIT)

    # Draw one yellow line from (-0.6, -0.4) to (0.6, 0.4)
    glColor3f(1.0, 1.0, 0.0)
    glBegin(GL_LINES)
    glVertex2f(-0.6, -0.4)
    glVertex2f(0.6, 0.4)
    glEnd()

    glFlush()


def main():
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(600, 400)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Single Line with GL_LINES")
    glutDisplayFunc(display)
    glutMainLoop()


if __name__ == "__main__":
    main()