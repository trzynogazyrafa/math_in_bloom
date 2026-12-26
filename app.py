import streamlit as st

from generator import generate_points
from visualization import draw_pattern

st.title("Math in Bloom")

alpha = st.slider(
    "Rotation",
    0.0, 1.0, 0.382,
    step=0.0001,
    format="%.4f"
)

n_points = st.slider(
    "Number of points",
    10, 5000, 300
)

size = st.slider(
    "Point size",
    1, 100, 40
)

x, y = generate_points(alpha, n_points)

fig = draw_pattern(x, y, size)

st.pyplot(fig)