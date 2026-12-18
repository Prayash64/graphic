# Computer Graphics Lab

A collection of Computer Graphics laboratory activities implemented using Python, OpenGL, GLFW, and NumPy.

## About the Project

This repository contains practical implementations of Computer Graphics concepts and algorithms. It is intended for learning and experimenting with computer graphics through Python programming.

## Technologies Used

- **Python** – Programming language
- **OpenGL (PyOpenGL)** – Graphics rendering
- **GLFW** – Window and input management
- **NumPy** – Numerical computations

## Project Structure

```text
graphic/
│
├── README.md
├── pyproject.toml
├── uv.lock
├── .gitignore
├── .python-version
│
└── src/
    └── graphic/
        ├── Week1/
        │   ├── README.md
        │   ├── week1.py
        │   └── week 1 .png
        │
        ├── Week2/
        │   ├── README.md
        │   ├── Question1/
        │   │   ├── question1.py
        │   │   ├── output.png
        │   │   └── README.md
        │   ├── Question2/
        │   │   ├── question2.py
        │   │   ├── output.png
        │   │   └── README.md
        │   ├── Question3/
        │   │   ├── question3.py
        │   │   ├── output.png
        │   │   └── README.md
        │   ├── Question4/
        │   │   ├── question4.py
        │   │   ├── output.png
        │   │   └── README.md
        │   └── Question5/
        │       ├── question5.py
        │       ├── output.png
        │       └── README.md
        │
        └── [Other lab activity folders]
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Prayash64/graphic.git
```

### 2. Navigate to the Project

```bash
cd graphic
```

### 3. Install Dependencies

Using `uv`:

```bash
uv sync
```

### 4. Run the Project

Run the relevant Python lab activity:

```bash
uv run python filename.py
```

Replace `filename.py` with the actual Python file you want to execute.

## Laboratory Activities

This section contains links to the Computer Graphics laboratory experiments and their implementation details.

| **Lab No.** | **Activity** | **Description** | **Status** |
|---|---|---|---|
| 1 | [Name Drawing Using GL_POLYGON](src/graphic/Week1/README.md) | Drawing the name PRAYASH using rectangles and quadrilaterals with OpenGL. | Completed |
| 2 | [Rasterization Algorithms & Data Visualization](src/graphic/Week2/README.md) | Normalized-coordinate implementations of DDA, Bresenham's line, Midpoint circle, Histogram (BLA), and Pie Chart in OpenGL. | Completed |
| 3 | To be added | To be updated. | Pending |
| 4 | To be added | To be updated. | Pending |
| 5 | To be added | To be updated. | Pending |

## Week 1 – Program Output

The first laboratory activity demonstrates drawing the name **PRAYASH** using the `GL_POLYGON` primitive in OpenGL.

For the complete explanation, source code, and output screenshot, visit the [Week 1 README](src/graphic/Week1/README.md).

## Week 2 – Program Output

The second laboratory activity demonstrates classical rasterization algorithms (DDA, Bresenham's Line, and Midpoint Circle) and data visualizations (Histogram and Pie Chart) inside OpenGL's normalized device coordinate (NDC) system.

For the complete explanation, algorithms, source code, and output screenshots, visit the [Week 2 README](src/graphic/Week2/README.md).

## Learning Objectives

- Understand fundamental concepts of Computer Graphics.
- Implement graphics algorithms using Python.
- Explore 2D and 3D graphics.
- Understand graphics rendering using OpenGL.
- Develop practical programming skills in Computer Graphics.

## Author

**Prayash Bhattarai**

GitHub: [Prayash64](https://github.com/Prayash64)

## Repository

[Computer Graphics – GitHub](https://github.com/Prayash64/graphic)

---

*This repository is maintained for academic learning and Computer Graphics laboratory practice.*