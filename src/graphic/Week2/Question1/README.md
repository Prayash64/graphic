# Question 1: Digital Differential Analyzer (DDA) Line Drawing Algorithm

Implementation of the **Digital Differential Analyzer (DDA)** line drawing algorithm in a **normalized device coordinate (NDC) system** (`[-1.0, 1.0]`) using Python, **GLFW**, and **PyOpenGL**.

## Overview

In OpenGL's default normalized coordinate space, the window spans from `(-1.0, -1.0)` at the bottom-left to `(1.0, 1.0)` at the top-right. Because DDA steps by discrete pixel increments, this implementation scales the normalized coordinate deltas (`dx`, `dy`) by half the viewport dimensions (`width / 2`, `height / 2`) to determine the exact number of steps needed for smooth, gap-free lines without changing the projection matrix.

The program draws reference X and Y axes along with four sample lines demonstrating different slopes:
- **Green:** Gentle positive slope `(-0.8, -0.4)` to `(0.8, 0.4)`
- **Red:** Steep negative slope `(-0.2, 0.85)` to `(0.2, -0.85)`
- **Blue:** Horizontal line `(-0.7, 0.6)` to `(0.7, 0.6)`
- **Yellow:** Vertical line `(0.5, -0.7)` to `(0.5, 0.7)`

## Algorithm

Given two normalized endpoints $(x_1, y_1)$ and $(x_2, y_2)$ in $[-1.0, 1.0]$, and viewport dimensions $W \times H$:

1. **Compute the normalized differences:**
   $$\Delta x = x_2 - x_1, \qquad \Delta y = y_2 - y_1$$

2. **Convert deltas to pixel-equivalent step counts:**
   $$\text{steps}_x = |\Delta x| \cdot \frac{W}{2}, \qquad \text{steps}_y = |\Delta y| \cdot \frac{H}{2}$$
   $$\text{steps} = \lfloor \max(\text{steps}_x, \text{steps}_y) \rfloor$$

3. **Handle the degenerate case:**
   - If $\text{steps} = 0$, plot the single point $(x_1, y_1)$ and stop.

4. **Calculate per-step normalized increments:**
   $$x_{\text{inc}} = \frac{\Delta x}{\text{steps}}, \qquad y_{\text{inc}} = \frac{\Delta y}{\text{steps}}$$

5. **Initialize and iterate:**
   - Set $x = x_1$, $y = y_1$.
   - Repeat for $i = 0$ to $\text{steps}$:
     - Plot the point $(x, y)$ using `glVertex2f(x, y)`.
     - Update $x \leftarrow x + x_{\text{inc}}$ and $y \leftarrow y + y_{\text{inc}}$.

## Output

![DDA Line Drawing Algorithm Output](./output.png)

## Files

- `question1.py` — GLFW + PyOpenGL implementation of the normalized DDA line drawing algorithm.
- `output.png` — Rendered output screenshot showing the axes and four test lines.
- `README.md` — Documentation, algorithm overview, and conclusion.

## Requirements

- Python 3.x
- `glfw`
- `PyOpenGL`


## How to Run

From this directory:
```powershell
uv run src\graphic\Week2\Question1\question1.py
```

## Conclusion
The Digital Differential Analyzer (DDA) line drawing algorithm was successfully implemented in a normalized device coordinate (NDC) system (`[-1.0, 1.0]`) using Python, **GLFW**, and **PyOpenGL**. By scaling the normalized deltas against the viewport dimensions (`width / 2` and `height / 2`), the algorithm generates continuous, gap-free lines across all slope cases—gentle, steep, horizontal, and vertical—while working directly in OpenGL's default coordinate space without modifying the projection matrix. This demonstrates how classical rasterization algorithms can be adapted from discrete pixel space to modern normalized rendering pipelines, though it also highlights DDA's reliance on floating-point arithmetic compared to integer-only methods like Bresenham's algorithm.
