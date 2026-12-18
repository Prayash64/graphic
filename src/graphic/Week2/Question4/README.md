# Question 4: Histogram using Bresenham's Line Algorithm

An implementation of a **Histogram** rendered entirely with **Bresenham's Line Algorithm (BLA)** in a **normalized device coordinate (NDC) system** (`[-1.0, 1.0]`) using Python, **GLFW**, and **PyOpenGL**.

## Overview

In OpenGL's default normalized coordinate space, the viewport spans from `(-1.0, -1.0)` at the bottom-left to `(1.0, 1.0)` at the top-right. Instead of relying on built-in line primitives (`GL_LINES`), this implementation constructs the entire histogram—including the X and Y axes, Y-axis tick marks, and every bar outline—using a normalized version of Bresenham's Line Algorithm (`draw_line_bla`).

Endpoints in normalized space are converted to integer pixel coordinates (`norm_to_pixel`) within an `800 × 600` window, rasterized using integer decision parameters for both gentle ($|m| \le 1$) and steep ($|m| > 1$) slopes, and mapped back to normalized coordinates (`pixel_to_norm`) for rendering with `glVertex2f`.

The program plots the dataset `data = [15, 42, 28, 60, 35, 75, 50, 20]` using:
- **Chart bounds:** X from `-0.8` to `0.85`, Y from `-0.75` to `0.8`
- **Axes and ticks:** Light gray axes with `5` evenly spaced horizontal tick marks along the Y-axis
- **Bars:** 8 evenly slotted bars with a 20% inter-bar gap, cycling through five distinct colors (green, blue, yellow, red, and purple)

## Algorithm

### 1. Coordinate Conversion (`norm_to_pixel` & `pixel_to_norm`)
Given window dimensions $W \times H$:
- **Normalized to pixel:**
  $$px = \text{round}\!\left((x + 1.0) \cdot 0.5 \cdot (W - 1)\right), \qquad py = \text{round}\!\left((y + 1.0) \cdot 0.5 \cdot (H - 1)\right)$$
- **Pixel to normalized:**
  $$x = \frac{2.0 \cdot px}{W - 1} - 1.0, \qquad y = \frac{2.0 \cdot py}{H - 1} - 1.0$$

### 2. Normalized Bresenham's Line Algorithm (`draw_line_bla`)
Given normalized endpoints $(x_1, y_1)$ and $(x_2, y_2)$:
1. Convert both endpoints to integer pixels $(px_1, py_1)$ and $(px_2, py_2)$.
2. Compute $dx = |px_2 - px_1|$, $dy = |py_2 - py_1|$, and step directions $s_x, s_y \in \{1, -1\}$.
3. Initialize $x = px_1$ and $y = py_1$.
4. **If $dx \ge dy$ (gentle slope):**
   - Set $p = 2dy - dx$.
   - Repeat $dx + 1$ times: plot $(x, y)$ in normalized coordinates; if $p \ge 0$, update $y \leftarrow y + s_y$ and $p \leftarrow p + 2(dy - dx)$, else $p \leftarrow p + 2dy$; then $x \leftarrow x + s_x$.
5. **If $dy > dx$ (steep slope):**
   - Set $p = 2dx - dy$.
   - Repeat $dy + 1$ times: plot $(x, y)$ in normalized coordinates; if $p \ge 0$, update $x \leftarrow x + s_x$ and $p \leftarrow p + 2(dx - dy)$, else $p \leftarrow p + 2dx$; then $y \leftarrow y + s_y$.

### 3. Histogram Construction (`draw_histogram`)
Given a list of non-negative values `data` of length $N$:
1. If `data` is empty, return immediately.
2. Compute bar layout within $[x_{\min}, x_{\max}] \times [y_{\min}, y_{\max}]$:
   $$\text{slot\_width} = \frac{x_{\max} - x_{\min}}{N}, \qquad \text{gap} = 0.2 \cdot \text{slot\_width}, \qquad \text{bar\_width} = \text{slot\_width} - \text{gap}$$
3. Draw the X-axis from $(x_{\min}, y_{\min})$ to $(x_{\max}, y_{\min})$ and Y-axis from $(x_{\min}, y_{\min})$ to $(x_{\min}, y_{\max})$ using `draw_line_bla`.
4. Draw `num_ticks = 5` horizontal tick marks along the Y-axis from $(x_{\min} - 0.025, t_y)$ to $(x_{\min}, t_y)$.
5. For each value $v_i$ at index $i$:
   - Compute horizontal span:
     $$x_{\text{left}} = x_{\min} + i \cdot \text{slot\_width} + \frac{\text{gap}}{2}, \qquad x_{\text{right}} = x_{\text{left}} + \text{bar\_width}$$
   - Scale height relative to $v_{\max} = \max(\text{data})$:
     $$y_{\text{top}} = y_{\min} + \frac{v_i}{v_{\max}} \cdot (y_{\max} - y_{\min})$$
   - Draw the left, top, and right edges of the bar using `draw_line_bla`.

## Output

![Histogram using Bresenham's Line Algorithm Output](./output.png)

## Files

- `question4.py` — GLFW and PyOpenGL implementation of the histogram using Bresenham's Line Algorithm.
- `output.png` — Rendered output screenshot showing the axes, tick marks, and 8 colored histogram bars.
- `README.md` — Project documentation, algorithm overview, and conclusion.

## Requirements

- Python 3.x
- `glfw`
- `PyOpenGL`

## How to Run

From this directory, run:

```powershell
uv run src\graphic\Week2\Question4\question4.py
```
## Conclusion

The histogram was successfully constructed and rendered in a normalized device coordinate (NDC) system (`[-1.0, 1.0]`) using Python, **GLFW**, and **PyOpenGL**, relying entirely on **Bresenham's Line Algorithm** to draw the axes, tick marks, and bars. Scaling each data value relative to the maximum value and viewport bounds ensures clean, proportional spacing without modifying OpenGL's projection matrix. This demonstrates how a low-level integer rasterization algorithm can serve as the building block for higher-level data visualization primitives like charts and graphs while avoiding floating-point arithmetic during line drawing.