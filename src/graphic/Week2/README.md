# Week 2: Rasterization Algorithms & Data Visualization in OpenGL

A complete collection of five Python implementations exploring classical computer graphics rasterization algorithms and data visualization inside OpenGL's **normalized device coordinate (NDC) system** (`[-1.0, 1.0]`) using **GLFW** and **PyOpenGL**.

## Table of Contents

- [Overview](#overview)
- [Summary Table](#summary-table)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [How to Run](#how-to-run)
- [Question 1: Digital Differential Analyzer (DDA) Line Drawing Algorithm](#question-1-digital-differential-analyzer-dda-line-drawing-algorithm)
- [Question 2: Bresenham's Line Drawing Algorithm](#question-2-bresenhams-line-drawing-algorithm)
- [Question 3: Midpoint Circle Drawing Algorithm](#question-3-midpoint-circle-drawing-algorithm)
- [Question 4: Histogram using Bresenham's Line Algorithm](#question-4-histogram-using-bresenhams-line-algorithm)
- [Question 5: Pie Chart using OpenGL](#question-5-pie-chart-using-opengl)
- [Overall Conclusion](#overall-conclusion)

---

## Overview

In OpenGL's default normalized coordinate space, the window spans from `(-1.0, -1.0)` at the bottom-left to `(1.0, 1.0)` at the top-right. Across all five exercises, classical rasterization algorithms and charts are adapted to run directly in NDC space on an `800 × 600` window without modifying the projection matrix.

## Summary Table

| # | Topic | Script | Core Technique | Test Cases / Dataset |
|---|-------|--------|----------------|----------------------|
| 1 | DDA Line Drawing | `question1.py` | Floating-point normalized stepping | 4 lines (gentle, steep, horizontal, vertical) |
| 2 | Bresenham's Line | `question2.py` | Integer decision parameter in pixel space | 6 lines covering all slopes & directions |
| 3 | Midpoint Circle | `question3.py` | Integer midpoint test + 8-way symmetry | 4 circles (concentric & off-center) |
| 4 | Histogram (BLA) | `question4.py` | Axes, ticks, & bars built strictly with BLA | `data = [15, 42, 28, 60, 35, 75, 50, 20]` |
| 5 | Pie Chart | `question5.py` | Aspect-corrected `GL_TRIANGLE_FAN` + `GL_LINE_LOOP` | `data = [30, 20, 15, 25, 10]` |

## Project Structure

```text
week2/
├── question1/
│   ├── question1.py
│   ├── output.png
│   └── README.md
├── question2/
│   ├── question2.py
│   ├── output.png
│   └── README.md
├── question3/
│   ├── question3.py
│   ├── output.png
│   └── README.md
├── question4/
│   ├── question4.py
│   ├── output.png
│   └── README.md
├── question5/
│   ├── question5.py
│   ├── output.png
│   └── README.md
└── README.md
```
## Summary Table

| # | Folder | Topic | Script | Core Technique | Test Cases / Dataset |
|---|--------|-------|--------|----------------|----------------------|
| 1 | [`question1/`](./question1/) | [DDA Line Drawing Algorithm](./question1/README.md) | `question1.py` | Floating-point normalized stepping | 4 lines (gentle, steep, horizontal, vertical) |
| 2 | [`question2/`](./question2/) | [Bresenham's Line Drawing Algorithm](./question2/README.md) | `question2.py` | Integer decision parameter in pixel space | 6 lines covering all slopes & directions |
| 3 | [`question3/`](./question3/) | [Midpoint Circle Drawing Algorithm](./question3/README.md) | `question3.py` | Integer midpoint test + 8-way symmetry | 4 circles (concentric & off-center) |
| 4 | [`question4/`](./question4/) | [Histogram using Bresenham's Line Algorithm](./question4/README.md) | `question4.py` | Axes, ticks, & bars built strictly with BLA | `data = [15, 42, 28, 60, 35, 75, 50, 20]` |
| 5 | [`question5/`](./question5/) | [Pie Chart using OpenGL](./question5/README.md) | `question5.py` | Aspect-corrected `GL_TRIANGLE_FAN` + `GL_LINE_LOOP` | `data = [30, 20, 15, 25, 10]` |

## Requirements

- Python 3.x
- `glfw`
- `PyOpenGL`

## How to Run

From the `Week2/` directory, run any question script using:

## How to Run

From the repository root (`graphic/`), run any question script using `uv`:

```powershell
uv run src\graphic\Week2\Question1\question1.py
uv run src\graphic\Week2\Question2\question2.py
uv run src\graphic\Week2\Question3\question3.py
uv run src\graphic\Week2\Question4\question4.py
uv run src\graphic\Week2\Question5\question5.py
```
## Week 2 – Program Output

The second laboratory activity focuses on implementing classical rasterization algorithms and graphical data visualization techniques using Python and OpenGL. All algorithms are implemented directly within OpenGL's **Normalized Device Coordinate (NDC) system**, ranging from `-1.0` to `1.0`, without modifying the default projection matrix.

This laboratory consists of five practical exercises, covering line drawing, circle generation, histogram construction, and pie chart visualization.

For detailed explanations, mathematical equations, algorithms, source code, and conclusions, visit the [Week 2 README](src/graphic/Week2/README.md).

### Question 1: DDA Line Drawing Algorithm

Implements the Digital Differential Analyzer (DDA) algorithm to draw a straight line by calculating intermediate points between two endpoints.

![DDA Line Drawing Algorithm Output](src/graphic/Week2/Question1/output.png)

[View Source Code](src/graphic/Week2/Question1/question1.py) | [View Documentation](src/graphic/Week2/Question1/README.md)

### Question 2: Bresenham's Line Drawing Algorithm

Implements Bresenham's Line Drawing Algorithm using integer-based calculations to determine the pixels required to generate a straight line efficiently.

![Bresenham's Line Drawing Algorithm Output](src/graphic/Week2/Question2/output.png)

[View Source Code](src/graphic/Week2/Question2/question2.py) | [View Documentation](src/graphic/Week2/Question2/README.md)

### Question 3: Midpoint Circle Drawing Algorithm

Implements the Midpoint Circle Drawing Algorithm to generate a circle using an efficient decision parameter and eight-way symmetry.

![Midpoint Circle Drawing Algorithm Output](src/graphic/Week2/Question3/output.png)

[View Source Code](src/graphic/Week2/Question3/question3.py) | [View Documentation](src/graphic/Week2/Question3/README.md)

### Question 4: Histogram Using Bresenham's Line Algorithm

Demonstrates histogram construction using Bresenham's Line Algorithm to draw the individual bars and represent data values graphically.

![Histogram Using Bresenham's Line Algorithm Output](src/graphic/Week2/Question4/output.png)

[View Source Code](src/graphic/Week2/Question4/question4.py) | [View Documentation](src/graphic/Week2/Question4/README.md)

### Question 5: Pie Chart Using OpenGL

Demonstrates graphical data representation through a pie chart, dividing a circle into proportional sectors using OpenGL.

![Pie Chart Using OpenGL Output](src/graphic/Week2/Question5/output.png)

[View Source Code](src/graphic/Week2/Question5/question5.py) | [View Documentation](src/graphic/Week2/Question5/README.md)

### Summary

All five exercises were successfully implemented using Python and OpenGL. The practical activities demonstrate the fundamental concepts of rasterization, geometric drawing algorithms, and graphical data representation.

Each question includes its Python source code, output screenshot, and a separate README file containing the implementation details.

## Overall Conclusion

Week 2 successfully demonstrated how foundational computer graphics rasterization algorithms and data visualization techniques operate directly within OpenGL's **normalized device coordinate (NDC) system** (`[-1.0, 1.0]`) without altering the projection matrix. Comparing the floating-point **DDA line algorithm** against integer-based **Bresenham's line** and **Midpoint circle** algorithms highlighted the efficiency, precision, and symmetry advantages of integer decision parameters and 8-way symmetry. Constructing the **histogram** entirely out of Bresenham line segments proved how low-level rasterization primitives compose into higher-level charts, while the **pie chart** illustrated how aspect-ratio correction and trigonometric parameterization with `GL_TRIANGLE_FAN` and `GL_LINE_LOOP` produce geometrically accurate, visually clear graphics on non-square viewports.