# Question 2: Bresenham's Line Drawing Algorithm

An implementation of **Bresenham's Line Drawing Algorithm** in a **normalized device coordinate (NDC) system** (`[-1.0, 1.0]`) using Python, **GLFW**, and **PyOpenGL**.

## Overview

In OpenGL's default normalized coordinate space, the viewport spans from `(-1.0, -1.0)` at the bottom-left to `(1.0, 1.0)` at the top-right. Because Bresenham's algorithm operates purely on integer pixel grids, this implementation converts normalized endpoints into integer pixel coordinates (`norm_to_pixel`) within an `800 × 600` window, runs the integer decision-parameter loop for both gentle ($|m| < 1$) and steep ($|m| \ge 1$) slopes, and maps each plotted pixel back to normalized space (`pixel_to_norm`) for rendering with `glVertex2f`.

The program draws reference X and Y axes along with six sample lines demonstrating all slope and direction cases:
- **Green:** Gentle positive slope `(-0.8, -0.3)` to `(0.8, 0.3)`
- **Cyan:** Gentle negative slope `(0.7, -0.5)` to `(-0.7, -0.1)`
- **Yellow:** Steep positive slope `(-0.4, -0.8)` to `(-0.1, 0.8)`
- **Red:** Steep negative slope `(0.2, 0.85)` to `(0.4, -0.85)`
- **Blue:** Horizontal line `(-0.7, 0.6)` to `(0.7, 0.6)`
- **Magenta:** Vertical line `(0.65, -0.7)` to `(0.65, 0.7)`

## Algorithm

Given two normalized endpoints $(x_1, y_1)$ and $(x_2, y_2)$ in $[-1.0, 1.0]$ and window dimensions $W \times H$:

1. **Convert normalized endpoints to integer pixel coordinates:**
   $$px = \text{round}\!\left((x + 1.0) \cdot 0.5 \cdot (W - 1)\right)$$
   $$py = \text{round}\!\left((y + 1.0) \cdot 0.5 \cdot (H - 1)\right)$$

2. **Compute absolute differences and step directions:**
   $$dx = |px_2 - px_1|, \qquad dy = |py_2 - py_1|$$
   $$s_x = \begin{cases} 1 & \text{if } px_2 \ge px_1 \\ -1 & \text{otherwise} \end{cases}, \qquad s_y = \begin{cases} 1 & \text{if } py_2 \ge py_1 \\ -1 & \text{otherwise} \end{cases}$$

3. **Initialize the starting pixel:**
   - Set $x = px_1$ and $y = py_1$.

4. **Handle the two slope cases:**
   - **Case 1: Gentle slope ($dx \ge dy$, i.e., $|m| \le 1$):**
     - Initialize decision parameter: $p = 2dy - dx$.
     - Repeat $dx + 1$ times:
       - Convert $(x, y)$ back to normalized coordinates $(nx, ny)$ and plot with `glVertex2f(nx, ny)`.
       - If $p \ge 0$: update $y \leftarrow y + s_y$ and $p \leftarrow p + 2(dy - dx)$.
       - Else: update $p \leftarrow p + 2dy$.
       - Update $x \leftarrow x + s_x$.
   - **Case 2: Steep slope ($dy > dx$, i.e., $|m| > 1$):**
     - Initialize decision parameter: $p = 2dx - dy$.
     - Repeat $dy + 1$ times:
       - Convert $(x, y)$ back to normalized coordinates $(nx, ny)$ and plot with `glVertex2f(nx, ny)`.
       - If $p \ge 0$: update $x \leftarrow x + s_x$ and $p \leftarrow p + 2(dx - dy)$.
       - Else: update $p \leftarrow p + 2dx$.
       - Update $y \leftarrow y + s_y$.

5. **Convert pixel coordinates back to normalized space for plotting:**
   $$nx = \frac{2.0 \cdot x}{W - 1} - 1.0, \qquad ny = \frac{2.0 \cdot y}{H - 1} - 1.0$$

## Output

![Bresenham Line Drawing Algorithm Output](./output.png)

## Files

- `question2.py` — GLFW and PyOpenGL implementation of the normalized Bresenham's line drawing algorithm.
- `output.png` — Rendered output screenshot showing the reference axes and six test lines.
- `README.md` — Project documentation, algorithm overview, and conclusion.

## Requirements

- Python 3.x
- `glfw`
- `PyOpenGL`

## How to Run

From this directory, run:

```powershell
uv run src\graphic\Week2\Question2\question2.py
```

## Conclusion

Bresenham's line drawing algorithm was successfully implemented within a normalized device coordinate (NDC) system (`[-1.0, 1.0]`) using Python, **GLFW**, and **PyOpenGL**. By mapping normalized coordinates to integer pixel space and using an integer decision parameter ($p$), the algorithm avoids floating-point arithmetic during rasterization while accurately rendering continuous, gap-free lines across all slope cases—gentle, steep, horizontal, vertical, and reversed directions. Compared to the DDA algorithm, Bresenham's approach is computationally more efficient and eliminates cumulative rounding errors, making it well suited for hardware-level rasterization pipelines.