# Question 3: Midpoint Circle Drawing Algorithm

An implementation of the **Midpoint Circle Drawing Algorithm** in a **normalized device coordinate (NDC) system** (`[-1.0, 1.0]`) using Python, **GLFW**, and **PyOpenGL**.

## Overview

In OpenGL's default normalized coordinate space, the viewport spans from `(-1.0, -1.0)` at the bottom-left to `(1.0, 1.0)` at the top-right. Because the Midpoint Circle Algorithm operates on an integer pixel grid, this implementation converts the normalized circle center into integer pixel coordinates (`norm_to_pixel`) and scales the normalized radius against half the smaller viewport dimension (`0.5 * min(width, height)`). It computes points for only one octant ($0 \le x \le y$), mirrors them across all **8 octants** (`plot_octant_points`) using circle symmetry, and maps each pixel back to normalized coordinates (`pixel_to_norm`) for rendering with `glVertex2f`.

The program draws reference X and Y axes along with four sample circles at different positions and radii:
- **Green:** Centered circle at `(0.0, 0.0)` with radius `0.6`
- **Cyan:** Concentric inner circle at `(0.0, 0.0)` with radius `0.3`
- **Yellow:** Upper-left circle at `(-0.5, 0.45)` with radius `0.25`
- **Red:** Lower-right circle at `(0.5, -0.45)` with radius `0.35`

## Algorithm

Given a normalized center $(x_c^{\text{norm}}, y_c^{\text{norm}})$, normalized radius $r^{\text{norm}}$, and window dimensions $W \times H$:

1. **Convert center and radius to integer pixel units:**
   $$x_c = \text{round}\!\left((x_c^{\text{norm}} + 1.0) \cdot 0.5 \cdot (W - 1)\right)$$
   $$y_c = \text{round}\!\left((y_c^{\text{norm}} + 1.0) \cdot 0.5 \cdot (H - 1)\right)$$
   $$r = \text{round}\!\left(r^{\text{norm}} \cdot 0.5 \cdot \min(W, H)\right)$$

2. **Handle the degenerate case:**
   - If $r \le 0$, convert $(x_c, y_c)$ back to normalized coordinates, plot the single center point, and stop.

3. **Initialize the first octant point and decision parameter:**
   - Set $x = 0$, $y = r$, and $p = 1 - r$.

4. **Iterate while $x \le y$:**
   - Plot the 8 symmetric points around $(x_c, y_c)$:
     $$(x_c \pm x,\; y_c \pm y) \quad \text{and} \quad (x_c \pm y,\; y_c \pm x)$$
     mapping each pixel back to normalized coordinates:
     $$nx = \frac{2.0 \cdot px}{W - 1} - 1.0, \qquad ny = \frac{2.0 \cdot py}{H - 1} - 1.0$$
   - Increment $x \leftarrow x + 1$.
   - Update the decision parameter $p$:
     - If $p < 0$: $p \leftarrow p + 2x + 1$.
     - Else: decrement $y \leftarrow y - 1$ and update $p \leftarrow p + 2(x - y) + 1$.

## Output

![Midpoint Circle Drawing Algorithm Output](./output.png)

## Files

- `question3.py` — GLFW and PyOpenGL implementation of the normalized Midpoint Circle Drawing Algorithm.
- `output.png` — Rendered output screenshot showing the reference axes and four test circles.
- `README.md` — Project documentation, algorithm overview, and conclusion.

## Requirements

- Python 3.x
- `glfw`
- `PyOpenGL`

## How to Run

From this directory, run:

```powershell
uv run src\graphic\Week2\Question3\question3.py
```
## Conclusion

The Midpoint Circle Drawing Algorithm was successfully implemented in a normalized device coordinate (NDC) system (`[-1.0, 1.0]`) using Python, **GLFW**, and **PyOpenGL**. By mapping the center and radius to integer pixel coordinates and exploiting 8-way circle symmetry, the algorithm only computes one-eighth of the circumference while using integer arithmetic to update the decision parameter ($p$). Scaling the radius against $\min(W, H)$ ensures proper circular proportions without altering the projection matrix, demonstrating an efficient rasterization approach that avoids expensive trigonometric or square-root operations.