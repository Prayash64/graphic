# Week 2: Rasterization Algorithms in OpenGL

A collection of four Python implementations exploring classical computer graphics rasterization algorithms using **Python and PyOpenGL**.

The laboratory covers line drawing, circle generation, and graphical object construction using fundamental computer graphics algorithms.

## Table of Contents

- [Overview](#overview)
- [Summary Table](#summary-table)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [How to Run](#how-to-run)
- [Question 1: Digital Differential Analyzer (DDA) Line Drawing Algorithm](#question-1-digital-differential-analyzer-dda-line-drawing-algorithm)
- [Question 2: Bresenham's Line Drawing Algorithm](#question-2-bresenhams-line-drawing-algorithm)
- [Question 3: Midpoint Circle Drawing Algorithm](#question-3-midpoint-circle-drawing-algorithm)
- [Question 4: Bicycle Drawing Using BLA, DDA and Midpoint Circle Algorithm](#question-4-bicycle-drawing-using-bla-dda-and-midpoint-circle-algorithm)
- [Overall Conclusion](#overall-conclusion)

---

## Overview

This laboratory demonstrates the implementation of fundamental computer graphics rasterization algorithms using Python and OpenGL.

The exercises explore different approaches to generating graphical objects, including integer-based line drawing, incremental coordinate calculations, and circle generation using symmetry.

The laboratory covers:

- Line drawing using the DDA algorithm.
- Line drawing using Bresenham's algorithm.
- Circle generation using the Midpoint Circle algorithm.
- Bicycle construction using BLA, DDA, and Midpoint Circle algorithms.

The programs use OpenGL for rendering and apply suitable coordinate systems and drawing techniques according to the requirements of each exercise.

## Summary Table

| # | Topic | Script | Core Technique |
|---|---|---|---|
| 1 | DDA Line Drawing | `question1.py` | Floating-point coordinate increments |
| 2 | Bresenham's Line Drawing | `question2.py` | Integer decision parameter |
| 3 | Midpoint Circle Drawing | `question3.py` | Integer midpoint test and eight-way symmetry |
| 4 | Bicycle Drawing | `bicycle.py` | BLA, DDA and Midpoint Circle |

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
└── Question4/
    ├── bicycle.py
    ├── output.png
    └── README.md
```

## Requirements

The following technologies and libraries are required to execute the laboratory programs:

- **Python 3.x** – Programming language.
- **PyOpenGL** – OpenGL graphics rendering.
- **GLFW** – Window creation for programs that use GLFW.
- **GLUT** – Window management for programs that use GLUT.
- **PyOpenGL_accelerate** – Optional PyOpenGL acceleration.

## How to Run

Make sure you are in the root directory of the repository (`graphic/`).

### 1. Install Dependencies

Using `uv`:

```bash
uv sync
```

For Question 4, install the required Python libraries:

```bash
uv add PyOpenGL PyOpenGL_accelerate
```

Make sure a compatible GLUT implementation is installed and available on your system for Question 4.

### 2. Run Individual Programs

Execute the following commands from the repository root:

```powershell
uv run python src/graphic/Week2/Question1/question1.py

uv run python src/graphic/Week2/Question2/question2.py

uv run python src/graphic/Week2/Question3/question3.py

uv run python src/graphic/Week2/Question4/question4.py
```

Each command launches the corresponding OpenGL window and displays the output of the selected algorithm or graphical implementation.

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

## Question 4: Bicycle Drawing Using BLA, DDA and Midpoint Circle Algorithm

This exercise demonstrates the construction of a complete bicycle using three classical computer graphics rasterization algorithms:

1. Bresenham's Line Algorithm (BLA).
2. Digital Differential Analyzer (DDA).
3. Midpoint Circle Drawing Algorithm.

The bicycle consists of two wheels, a triangular frame, a seat post, handlebars, and a front fork.

The algorithms are combined to construct the complete bicycle using pixel-based coordinates.

**Key Concepts:**

- Uses Bresenham's Line Algorithm to draw the main straight components of the bicycle frame.
- Uses DDA to draw the front fork, seat post, and handlebar components.
- Uses the Midpoint Circle Drawing Algorithm to draw both bicycle wheels.
- Applies eight-way symmetry for efficient circle generation.
- Uses multiple concentric circles to make the wheels appear thicker.
- Uses OpenGL points to display the generated pixels.
- Uses GLUT and PyOpenGL for window creation and graphical rendering.

**Bicycle Construction:**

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

**Implementation:** `question4.py`

**Window Dimensions:** `900 × 600 pixels`

**Output:**

![Bicycle Drawing Using BLA, DDA and Midpoint Circle Algorithm](Question4/output.png)

[View Source Code](Question4/bicycle.py) | [View Documentation](Question4/README.md)

---

## Overall Conclusion

Week 2 successfully demonstrates the implementation of fundamental computer graphics rasterization algorithms using Python and OpenGL.

The practical exercises explore the differences between the floating-point **DDA Line Drawing Algorithm** and integer-based **Bresenham's Line Drawing Algorithm**, highlighting their approaches to generating straight lines.

The **Midpoint Circle Drawing Algorithm** demonstrates the importance of decision parameters and eight-way symmetry in efficiently generating circular shapes.

Furthermore, constructing a **bicycle using BLA, DDA, and Midpoint Circle Drawing Algorithm** illustrates how multiple rasterization techniques can be combined to create a complete graphical object.

Overall, these four exercises strengthen the understanding of rasterization, geometric algorithms, coordinate systems, line drawing, circle generation, and graphical object construction in computer graphics.

---

*Computer Graphics Laboratory – Week 2 | Python, OpenGL, GLFW & GLUT*