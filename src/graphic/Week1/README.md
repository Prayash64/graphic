# PRAYASH – Name Drawing Using GL_POLYGON

## Lab Activity: Drawing Text Using OpenGL

### Description
This program demonstrates the use of Python and OpenGL to draw the name **PRAYASH** using geometric shapes. Each character is constructed using rectangles and quadrilaterals with the `GL_POLYGON` primitive.

The program uses custom functions to draw individual letters and combines them to display the complete name in a graphical window.

### Objectives
- To understand the basic concepts of computer graphics using OpenGL.
- To learn how to draw 2D shapes using `GL_POLYGON`.
- To understand the use of vertices and coordinates in OpenGL.
- To create custom functions for drawing geometric shapes.
- To display text-like characters using basic graphical primitives.

### Technologies Used
- Python
- PyOpenGL
- OpenGL
- GLUT

### Functions Used

| Function | Purpose |
|---|---|
| `draw_rect()` | Draws a filled rectangle. |
| `draw_quad()` | Draws a filled four-point polygon. |
| `draw_p()` | Draws the letter P. |
| `draw_r()` | Draws the letter R. |
| `draw_a()` | Draws the letter A. |
| `draw_y()` | Draws the letter Y. |
| `draw_s()` | Draws the letter S. |
| `draw_h()` | Draws the letter H. |
| `display()` | Displays all the letters in the window. |
| `main()` | Initializes OpenGL and creates the graphics window. |

### How the Program Works
1. The program initializes the GLUT environment.
2. A graphics window of size 980 × 360 pixels is created.
3. The background color is set to a dark shade.
4. The drawing color is set to golden yellow.
5. Individual letters are created using rectangles and quadrilaterals.
6. The letters are positioned using 2D coordinates.
7. `glFlush()` ensures that the drawing commands are executed.

### Installation

Install the required Python libraries:

```bash
pip install PyOpenGL PyOpenGL_accelerate glfw numpy
```

### Run the Program

```bash
python filename.py
```

Replace `filename.py` with the actual name of your Python file.

### Expected Output
A graphics window displaying the name **PRAYASH** in golden-yellow color against a dark background.

### Concepts Learned
- 2D graphics programming
- Polygon drawing using `GL_POLYGON`
- Vertex-based shape construction
- Coordinate positioning
- OpenGL color and window initialization
- Modular programming using Python functions

### Conclusion
This activity demonstrates how basic geometric shapes can be combined to create letters using OpenGL. It helps develop an understanding of polygon drawing, vertex positioning, and fundamental 2D computer graphics concepts.