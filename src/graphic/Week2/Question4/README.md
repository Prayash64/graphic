# Question 4: Bicycle Drawing Using BLA, DDA and Midpoint Circle Drawing Algorithm

An implementation of a **Bicycle Drawing** using three computer graphics rasterization algorithms: **Bresenham's Line Algorithm (BLA)**, **Digital Differential Analyzer (DDA)**, and **Midpoint Circle Drawing Algorithm**. The program is developed using Python, **GLUT**, and **PyOpenGL** using a pixel-based coordinate system.

## Overview

This project demonstrates how basic rasterization algorithms can be used together to construct a bicycle using OpenGL.

The bicycle consists of two circular wheels, a bicycle frame, a seat, handlebars, and a front fork.

The three algorithms are used as follows:

- **Bresenham's Line Algorithm (BLA):** Draws the straight line segments of the bicycle frame using integer-based calculations and a decision parameter.
- **Digital Differential Analyzer (DDA):** Draws the front fork, seat post, and handlebar components using incremental coordinate calculations.
- **Midpoint Circle Drawing Algorithm:** Draws the two bicycle wheels using eight-way symmetry.

The program displays the complete bicycle in a single OpenGL window.

The window dimensions are **900 × 600 pixels**. All drawing algorithms work with integer pixel coordinates, and the generated pixels are displayed using OpenGL.

## Algorithm

### 1. Coordinate System

The program uses a pixel-based coordinate system.

The OpenGL orthographic projection is initialized using:

```python
gluOrtho2D(0, WIDTH, 0, HEIGHT)
```

Where:

- `WIDTH = 900` represents the window width.
- `HEIGHT = 600` represents the window height.
- The origin `(0, 0)` is located at the bottom-left corner.
- The X-coordinate increases towards the right.
- The Y-coordinate increases upwards.

The algorithms generate integer pixel positions, which are plotted using the `glVertex2i()` function.

### 2. Bresenham's Line Algorithm (BLA)

Bresenham's Line Algorithm is used to draw the main straight components of the bicycle frame.

The algorithm works as follows:

1. Take the starting and ending coordinates of the line.
2. Calculate the absolute differences:

   \[
   dx=|x_2-x_1|,\qquad dy=|y_2-y_1|
   \]

3. Determine the direction of movement using \(s_x\) and \(s_y\).
4. Initialize the error parameter:

   \[
   err=dx-dy
   \]

5. Calculate the doubled error:

   \[
   e_2=2\times err
   \]

6. Update the X-coordinate if:

   \[
   e_2>-dy
   \]

7. Update the Y-coordinate if:

   \[
   e_2<dx
   \]

8. Continue plotting pixels until the ending coordinate is reached.

BLA is used to draw the following bicycle components:

- Seat joint to bottom bracket.
- Bottom bracket to head joint.
- Seat joint to rear wheel hub.
- Bottom frame connection.
- Top horizontal frame.

The `glPointSize()` function is used to increase the thickness of the lines.

### 3. Digital Differential Analyzer (DDA)

The DDA algorithm is used to draw additional straight components of the bicycle.

The algorithm works as follows:

1. Take the starting and ending coordinates.
2. Calculate the coordinate differences:

   \[
   dx=x_2-x_1
   \]

   \[
   dy=y_2-y_1
   \]

3. Calculate the number of steps:

   \[
   steps=\max(|dx|,|dy|)
   \]

4. Calculate the X and Y increments:

   \[
   x_{inc}=\frac{dx}{steps}
   \]

   \[
   y_{inc}=\frac{dy}{steps}
   \]

5. Initialize the starting coordinates.
6. Increment the X and Y coordinates at each step.
7. Round the coordinates to the nearest integer pixel.
8. Plot each generated pixel until all steps are completed.

DDA is used to draw the following bicycle components:

- Front fork.
- Seat post.
- Handlebar stem.
- Handlebar connection.
- Right handlebar stem.
- Handlebar top.
- Curved-looking handlebar end using connected line segments.

The `glPointSize()` function is used to control the thickness of the generated lines.

### 4. Midpoint Circle Drawing Algorithm

The Midpoint Circle Drawing Algorithm is used to draw the two bicycle wheels.

The algorithm uses eight-way symmetry to generate the circle points efficiently.

The initial values are:

\[
x=0,\qquad y=r
\]

\[
p=1-r
\]

Where:

- \(r\) is the circle radius.
- \(p\) is the initial decision parameter.
- \((x_c,y_c)\) is the circle center.

The algorithm works as follows:

1. Initialize the circle center and radius.
2. Set \(x=0\), \(y=r\), and \(p=1-r\).
3. Calculate and plot the eight symmetric points:

   \[
   (x_c\pm x,y_c\pm y)
   \]

   \[
   (x_c\pm y,y_c\pm x)
   \]

4. Increment \(x\) by one.
5. If \(p<0\), update:

   \[
   p=p+2x+1
   \]

6. Otherwise, decrement \(y\) and update:

   \[
   p=p+2(x-y)+1
   \]

7. Continue until \(x>y\).

The algorithm is applied separately to the rear and front wheels.

To make the wheels appear thicker, three concentric circles with slightly different radii are drawn for each wheel.

The wheel coordinates are:

| Wheel | Center (X, Y) | Radii |
|---|---|---|
| Rear wheel | (200, 180) | 145, 141, 137 |
| Front wheel | (680, 180) | 145, 141, 137 |

## Bicycle Construction

The bicycle is constructed using the following components:

| Component | Drawing Algorithm |
|---|---|
| Rear wheel | Midpoint Circle |
| Front wheel | Midpoint Circle |
| Main bicycle frame | BLA |
| Top horizontal frame | BLA |
| Bottom frame connection | BLA |
| Seat post | DDA |
| Handlebar | DDA |
| Front fork | DDA |

The BLA and DDA algorithms are combined to construct different parts of the same bicycle. The Midpoint Circle Drawing Algorithm is used to draw both wheels.

## Output

### Bicycle Using BLA, DDA and Midpoint Circle Algorithm

The output displays a complete bicycle with two wheels, a triangular frame, handlebars, a seat post, and a front fork.

The bicycle is drawn using all three rasterization algorithms in a single OpenGL window.

![Bicycle Drawing Using BLA, DDA and Midpoint Circle Algorithm](./output.png)

## Files

- `bicycle.py` — Python implementation of BLA, DDA, and Midpoint Circle Drawing Algorithm.
- `output.png` — Screenshot of the bicycle drawn using all three algorithms.
- `README.md` — Project documentation, algorithm explanations, and output details.

## Requirements

- Python 3.x
- PyOpenGL
- PyOpenGL_accelerate (optional)
- GLUT (provided through a compatible GLUT installation)

## Installation

Install the required Python libraries using:

```bash
uv add PyOpenGL PyOpenGL_accelerate
```

Make sure a compatible GLUT implementation is installed and available on your system.

## How to Run

From the repository root directory, execute:

```powershell
uv run python src/graphic/Week2/Question4/question4.py
```

Alternatively, from the `Question4` directory, execute:

```powershell
uv run python bicycle.py
```

After executing the program, an OpenGL window of size 900 × 600 pixels opens and displays the complete bicycle.

## Conclusion

The bicycle was successfully constructed using three rasterization algorithms: Bresenham's Line Algorithm, Digital Differential Analyzer, and Midpoint Circle Drawing Algorithm.

BLA was used to draw the main straight components of the bicycle frame. DDA was used to draw the front fork, seat post, and handlebar components. The Midpoint Circle Drawing Algorithm was used to draw both wheels using eight-way symmetry.

This implementation demonstrates how different rasterization algorithms can be combined to create a complete graphical object using Python, GLUT, and PyOpenGL.