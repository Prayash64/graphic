# Week 2: Rasterization Algorithms & Data Visualization in OpenGL

A complete collection of five Python implementations exploring classical computer graphics rasterization algorithms and data visualization techniques inside OpenGL's **Normalized Device Coordinate (NDC) system** (`[-1.0, 1.0]`) using **GLFW** and **PyOpenGL**.

## Table of Contents

- [Overview](#overview)
- [Summary Table](#summary-table)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [How to Run](#how-to-run)
- [Question 1: Digital Differential Analyzer (DDA) Line Drawing Algorithm](#question-1-digital-differential-analyzer-dda-line-drawing-algorithm)
- [Question 2: Bresenham's Line Drawing Algorithm](#question-2-bresenhams-line-drawing-algorithm)
- [Question 3: Midpoint Circle Drawing Algorithm](#question-3-midpoint-circle-drawing-algorithm)
- [Question 4: Histogram Using Bresenham's Line Algorithm](#question-4-histogram-using-bresenhams-line-algorithm)
- [Question 5: Pie Chart Using OpenGL](#question-5-pie-chart-using-opengl)
- [Overall Conclusion](#overall-conclusion)

---

## Overview

In OpenGL's default normalized coordinate space, the window spans from `(-1.0, -1.0)` at the bottom-left to `(1.0, 1.0)` at the top-right.

Across all five exercises, classical rasterization algorithms and data visualization techniques are adapted to run directly in NDC space on an `800 × 600` window without modifying the projection matrix.

The laboratory covers:

- Line drawing using the DDA algorithm.
- Line drawing using Bresenham's algorithm.
- Circle generation using the Midpoint Circle algorithm.
- Histogram construction using Bresenham's Line Algorithm.
- Pie chart visualization using OpenGL.

## Summary Table

| # | Topic | Script | Core Technique | Test Cases / Dataset |
|---|---|---|---|---|
| 1 | DDA Line Drawing | `question1.py` | Floating-point normalized stepping | 4 lines (gentle, steep, horizontal, vertical) |
| 2 | Bresenham's Line | `question2.py` | Integer decision parameter in pixel space | 6 lines covering different slopes and directions |
| 3 | Midpoint Circle | `question3.py` | Integer midpoint test and 8-way symmetry | 4 circles (concentric and off-center) |
| 4 | Histogram (BLA) | `question4.py` | Axes, ticks, and bars built using BLA | `[15, 42, 28, 60, 35, 75, 50, 20]` |
| 5 | Pie Chart | `question5.py` | Aspect-corrected `GL_TRIANGLE_FAN` and `GL_LINE_LOOP` | `[30, 20, 15, 25, 10]` |

## Project Structure

```text
Week2/
│
├── README.md
│
├── Question1/
│   ├── question1.py
│   ├── output.png
│   └── README.md
│
├── Question2/
│   ├── question2.py
│   ├── output.png
│   └── README.md
│
├── Question3/
│   ├── question3.py
│   ├── output.png
│   └── README.md
│
├── Question4/
│   ├── question4.py
│   ├── output.png
│   └── README.md
│
└── Question5/
    ├── question5.py
    ├── output.png
    └── README.md
```

## Requirements

The following technologies and libraries are required to execute the laboratory programs:

- **Python 3.x** – Programming language.
- **GLFW** – Window creation and input management.
- **PyOpenGL** – OpenGL graphics rendering.
- **NumPy** – Numerical computations.

## How to Run

Make sure you are in the root directory of the repository (`graphic/`).

### 1. Install Dependencies

Using `uv`:

```bash
uv sync
```

### 2. Run Individual Programs

Execute the following commands from the repository root:

```powershell
uv run python src/graphic/Week2/Question1/question1.py

uv run python src/graphic/Week2/Question2/question2.py

uv run python src/graphic/Week2/Question3/question3.py

uv run python src/graphic/Week2/Question4/question4.py

uv run python src/graphic/Week2/Question5/question5.py
```

Each command launches the corresponding OpenGL window and displays the output of the selected algorithm or visualization.

---

## Question 1: Digital Differential Analyzer (DDA) Line Drawing Algorithm

The Digital Differential Analyzer (DDA) is a fundamental line drawing algorithm used to generate a straight line between two endpoints.

It calculates intermediate points using floating-point increments based on the differences between the starting and ending coordinates.

**Key Concepts:**
- Calculates the differences in X and Y coordinates.
- Determines the number of steps using the maximum coordinate difference.
- Computes incremental X and Y values.
- Plots intermediate points to generate a straight line.

**Implementation:** `question1.py`

**Output:**

![DDA Line Drawing Algorithm Output](Question1/output.png)

[View Source Code](Question1/question1.py) | [View Documentation](Question1/README.md)

---

## Question 2: Bresenham's Line Drawing Algorithm

Bresenham's Line Drawing Algorithm generates a straight line using integer arithmetic and a decision parameter to determine the next pixel position.

Compared with DDA, Bresenham's algorithm reduces floating-point calculations and provides an efficient approach to rasterization.

**Key Concepts:**
- Uses an integer-based decision parameter.
- Determines the next pixel position efficiently.
- Supports different line slopes and directions.
- Reduces unnecessary floating-point calculations.

**Implementation:** `question2.py`

**Output:**

![Bresenham's Line Drawing Algorithm Output](Question2/output.png)

[View Source Code](Question2/question2.py) | [View Documentation](Question2/README.md)

---

## Question 3: Midpoint Circle Drawing Algorithm

The Midpoint Circle Drawing Algorithm generates a circle by evaluating a decision parameter to determine the next point along the circumference.

It takes advantage of the eight-way symmetry of a circle to calculate multiple points from a single computed point.

**Key Concepts:**
- Uses a midpoint decision parameter.
- Applies eight-way symmetry.
- Reduces the number of calculations required.
- Generates circular shapes efficiently using integer arithmetic.

**Implementation:** `question3.py`

**Output:**

![Midpoint Circle Drawing Algorithm Output](Question3/output.png)

[View Source Code](Question3/question3.py) | [View Documentation](Question3/README.md)

---

## Question 4: Histogram Using Bresenham's Line Algorithm

This exercise demonstrates histogram construction using Bresenham's Line Algorithm (BLA).

The algorithm is used to draw the histogram's axes, tick marks, and individual bars, representing numerical data graphically.

**Dataset:**

```python
data = [15, 42, 28, 60, 35, 75, 50, 20]
```

**Key Concepts:**
- Constructs histogram axes.
- Draws individual bars using Bresenham's Line Algorithm.
- Represents numerical values graphically.
- Demonstrates how low-level rasterization algorithms can be used to construct data visualizations.

**Implementation:** `question4.py`

**Output:**

![Histogram Using Bresenham's Line Algorithm Output](Question4/output.png)

[View Source Code](Question4/question4.py) | [View Documentation](Question4/README.md)

---

## Question 5: Pie Chart Using OpenGL

This exercise demonstrates graphical data visualization through a pie chart using OpenGL.

The circle is divided into proportional sectors based on the given dataset. OpenGL primitives such as `GL_TRIANGLE_FAN` and `GL_LINE_LOOP` are used to generate the pie chart.

**Dataset:**

```python
data = [30, 20, 15, 25, 10]
```

**Key Concepts:**
- Divides a circle into proportional sectors.
- Uses trigonometric calculations to determine sector angles.
- Applies aspect-ratio correction for accurate circular rendering.
- Uses `GL_TRIANGLE_FAN` to draw filled sectors.
- Uses `GL_LINE_LOOP` to outline the pie chart.

**Implementation:** `question5.py`

**Output:**

![Pie Chart Using OpenGL Output](Question5/output.png)

[View Source Code](Question5/question5.py) | [View Documentation](Question5/README.md)

---

## Overall Conclusion

Week 2 successfully demonstrates the implementation of fundamental computer graphics rasterization algorithms and data visualization techniques using Python and OpenGL.

The practical exercises explore the differences between the floating-point **DDA Line Drawing Algorithm** and integer-based **Bresenham's Line Drawing Algorithm**, highlighting their approaches to generating straight lines.

The **Midpoint Circle Drawing Algorithm** demonstrates the importance of decision parameters and eight-way symmetry in efficiently generating circular shapes.

Furthermore, constructing a **histogram** using Bresenham's Line Algorithm illustrates how fundamental rasterization techniques can be combined to create meaningful graphical representations of numerical data.

Finally, the **pie chart implementation** demonstrates how OpenGL primitives, trigonometric calculations, and aspect-ratio correction can be combined to produce proportional graphical visualizations.

Overall, these five exercises strengthen the understanding of rasterization, geometric algorithms, coordinate systems, and graphical data representation in computer graphics.

---

*Computer Graphics Laboratory – Week 2 | Python, GLFW & PyOpenGL*