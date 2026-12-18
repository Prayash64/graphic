# Question 5: Pie Chart using OpenGL

An implementation of a **Pie Chart** rendered in a **normalized device coordinate (NDC) system** (`[-1.0, 1.0]`) using Python, **GLFW**, and **PyOpenGL**.

## Overview

In OpenGL's default normalized coordinate space, the viewport spans from `(-1.0, -1.0)` at the bottom-left to `(1.0, 1.0)` at the top-right. On a non-square window (`800 × 600`), drawing a circle with equal X and Y radii produces an ellipse. To keep the pie chart perfectly circular without modifying the projection matrix, this implementation applies an aspect-ratio correction factor ($\text{aspect} = H / W$) to the horizontal radius (`rx = radius * aspect`, `ry = radius`).

Each slice is rendered as a filled wedge using `GL_TRIANGLE_FAN` anchored at the origin `(0.0, 0.0)`, followed by a dark border outline using `GL_LINE_LOOP` to visually separate adjacent slices.

The program visualizes the dataset `data = [30, 20, 15, 25, 10]` (total = `100`) with five distinct colors:
- **Green:** `30` (30%, `108°`)
- **Blue:** `20` (20%, `72°`)
- **Yellow:** `15` (15%, `54°`)
- **Red:** `25` (25%, `90°`)
- **Purple:** `10` (10%, `36°`)

## Algorithm

Given a list of non-negative values `data`, a list of RGB `colors`, `radius` ($0.65$), `segments_per_circle` ($120$), and window dimensions $W \times H$:

1. **Compute the total sum:**
   $$\text{total} = \sum_{i} \text{data}[i]$$
   - If $\text{total} \le 0$, return immediately.

2. **Apply aspect-ratio correction for a circular shape:**
   $$\text{aspect} = \frac{H}{W}, \qquad r_x = \text{radius} \cdot \text{aspect}, \qquad r_y = \text{radius}$$

3. **Initialize the starting angle:**
   - Set $\theta_{\text{start}} = 0.0$.

4. **Iterate over each value $v_i$ in `data`:**
   - If $v_i \le 0$, skip to the next slice.
   - Compute the slice's angular span and ending angle:
     $$\Delta\theta = \frac{v_i}{\text{total}} \cdot 2\pi, \qquad \theta_{\text{end}} = \theta_{\text{start}} + \Delta\theta$$
   - Determine the number of arc segments for smooth curvature (minimum 8):
     $$\text{segments} = \max\!\left(8,\; \left\lfloor \text{segments\_per\_circle} \cdot \frac{v_i}{\text{total}} \right\rfloor\right)$$
   - **Draw the filled slice (`GL_TRIANGLE_FAN`):**
     - Set the slice color `colors[i % len(colors)]`.
     - Emit the center vertex $(0.0, 0.0)$.
     - For `step = 0` to `segments`:
       $$\theta = \theta_{\text{start}} + \frac{\text{step}}{\text{segments}} \cdot \Delta\theta$$
       $$x = r_x \cos(\theta), \qquad y = r_y \sin(\theta)$$
       and emit vertex $(x, y)$.
   - **Draw the slice border (`GL_LINE_LOOP`):**
     - Set color to match the background `(0.08, 0.08, 0.12)` with line width `2.0`.
     - Emit $(0.0, 0.0)$ followed by the same arc vertices $(x, y)$ to outline the wedge cleanly.
   - Advance $\theta_{\text{start}} \leftarrow \theta_{\text{end}}$.

## Output

![Pie Chart using OpenGL Output](./output.png)

## Files

- `question5.py` — GLFW and PyOpenGL implementation of the aspect-corrected pie chart.
- `output.png` — Rendered output screenshot showing the 5-slice pie chart.
- `README.md` — Project documentation, algorithm overview, and conclusion.

## Requirements

- Python 3.x
- `glfw`
- `PyOpenGL`

## How to Run

From this directory, run:

```powershell
uv run src\graphic\Week2\Question5\question5.py
```
## Conclusion

The pie chart was successfully implemented and rendered in a normalized device coordinate (NDC) system (`[-1.0, 1.0]`) using Python, **GLFW**, and **PyOpenGL**. By scaling the horizontal radius with the window's aspect ratio (`HEIGHT / WIDTH`), the chart maintains a true circular shape directly within OpenGL's default coordinate space without altering the projection matrix. Combining `GL_TRIANGLE_FAN` for filled wedges with `GL_LINE_LOOP` borders produces smooth, clearly separated proportional slices, demonstrating how trigonometric parameterization and basic OpenGL primitives can be used to build effective data visualizations.