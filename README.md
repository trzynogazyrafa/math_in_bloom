# Math in Bloom

### Exploring the intersection of mathematics, nature and generative art

Math in Bloom is an interactive Python application for generating
phyllotactic patterns and exploring the mathematical principles
behind their geometry.

The project investigates how simple mathematical rules can produce
complex visual structures, with particular emphasis on the golden ratio,
the golden angle, the Fibonacci sequence, and the properties of
rational and irrational numbers.

## Phyllotaxis

Phyllotaxis describes the arrangement of leaves, seeds, petals,
and other botanical structures.

Examples of phyllotactic patterns can be found in sunflowers,
pinecones, succulents, and many other natural structures.

These patterns can be modelled mathematically by placing consecutive
points at a fixed angular increment and an increasing distance
from the origin.

## Mathematical model

The position of the $n$-th point is defined using polar coordinates:

$$
\theta_n = 2\pi n\alpha
$$

$$
r_n = c\sqrt{n}
$$

The corresponding Cartesian coordinates are:

$$
x_n = c\sqrt{n}\cos(2\pi n\alpha)
$$

$$
y_n = c\sqrt{n}\sin(2\pi n\alpha)
$$

where:

- $n$ is the point index,
- $\alpha$ is the fraction of a full rotation between consecutive points,
- $\theta_n$ is the angular position,
- $r_n$ is the radial distance from the origin,
- $c$ is a scaling factor.

The square-root relationship between the radial distance and the point
index produces an approximately uniform point density over the area.

## The golden ratio

The golden ratio is an irrational number defined as:

$$
\varphi = \frac{1+\sqrt{5}}{2}
\approx 1.618034
$$

It is closely related to the Fibonacci sequence:

$$
0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, \ldots
$$

The ratio of consecutive Fibonacci numbers converges to the golden ratio:

$$
\lim_{n\to\infty}\frac{F_{n+1}}{F_n}=\varphi
$$

## The golden angle

The golden angle divides a full rotation into two parts whose
ratio is equal to the golden ratio.

Expressed as a fraction of a full rotation:

$$
\alpha_g = \frac{1}{\varphi^2}
= \frac{3-\sqrt{5}}{2}
\approx 0.381966
$$

In degrees:

$$
\theta_g = 360^\circ \cdot \alpha_g
\approx 137.507764^\circ
$$

Repeated rotations by the golden angle produce a characteristic
phyllotactic arrangement.

The golden ratio is particularly resistant to approximation by
rational numbers with small denominators. In the phyllotactic model,
this property helps prevent points from repeatedly aligning along
the same radial directions.

Under appropriate conditions, the numbers of visible spiral arms
often correspond to consecutive Fibonacci numbers.

## Rational and irrational rotations

The rotation parameter determines the geometric structure
of the generated pattern.

For a rational rotation parameter:

$$
\alpha = \frac{p}{q}
$$

where $p$ and $q$ are coprime integers, the angular positions
repeat after $q$ steps, producing $q$ distinct radial directions.

For irrational values of $\alpha$, the angular positions never
repeat exactly.

Even small changes in the rotation parameter can lead to
substantially different visual patterns.

This makes phyllotaxis an interesting subject for exploring
number theory through visual experimentation.

## Pattern Gallery

| α = 1/4 | α = 0.245 | α = 1/3 |
| :---: | :---: | :---: |
| ![](examples/rotation_025.png) | ![](examples/rotation_0245.png) | ![](examples/rotation_0333.png) |
| α = 0.407 | Golden angle | α = π − 3 |
| ![](examples/rotation_0407.png) | ![](examples/golden_angle.png) | ![](examples/pi_rotation.png) |

## Features

- Interactive adjustment of the rotation parameter
- Customizable number of points
- Adjustable point size
- Adjustable shape
- Black-and-white pattern generation
- Real-time visualization
- Export patterns in PNG, SVG, and PDF formats

## Technologies

- Python
- NumPy
- Matplotlib
- Streamlit

## Project structure

```text
math_in_bloom/
├── app.py
├── generator.py
├── visualization.py
├── generate_gallery.py
├── requirements.txt
├── README.md
└── examples/
    ├── rotation_025.png
    ├── rotation_0245.png
    ├── rotation_0333.png
    ├── rotation_0407.png
    ├── golden_angle.png
    └── pi_rotation.png
```

- `app.py` — interactive Streamlit application and user interface.
- `generator.py` — mathematical model and point generation.
- `visualization.py` — graphical representation of phyllotactic patterns.
- `generate_gallery.py` — automated generation of example patterns.
- `requirements.txt` — project dependencies.
- `README.md` — project documentation and mathematical background.
- `examples/` — gallery of generated patterns illustrating the effects
  of different rotation parameters.

## Installation

Clone the repository:

```bash
git clone https://github.com/trzynogazyrafa/math_in_bloom.git
cd math_in_bloom
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Future development

- Alternative radial growth functions
- Adjustable circle outlines and fill styles
- Visualization of Fibonacci spirals
- Interactive exploration of rational and irrational rotations
- Continued fraction analysis
- Automatic detection of spiral families
- Analysis of distances between neighboring points
- Comparison of point distribution uniformity
- Gallery of mathematically interesting patterns

## Project motivation

Math in Bloom is an exploration of how mathematical abstraction
can become a tool for artistic expression.

The project combines mathematical modelling, programming,
numerical experimentation, and generative art.
