import streamlit as st
from io import BytesIO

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

# Marker shape selection
markers = {
    "Circle": "o",
    "Square": "s",
    "Triangle": "^",
    "Down triangle": "v",
    "Diamond": "D",
    "Star": "*",
    "Pentagon": "p",
    "Hexagon": "h",
    "Cross": "X",
    "Plus": "P"
}

shape = st.selectbox(
    label="Marker shape",
    options=list(markers.keys())
)

x, y = generate_points(alpha, n_points)

fig = draw_pattern(
    x, y,
    size=size,
    marker=markers[shape]
)

st.pyplot(fig)

formats = {
    "png": "image/png",
    "svg": "image/svg+xml",
    "pdf": "application/pdf"
}

columns = st.columns(len(formats))

for col, (fmt, mime) in zip(columns, formats.items()):

    buffer = BytesIO()

    fig.savefig(
        buffer,
        format=fmt,
        dpi=300,
        bbox_inches="tight",
        facecolor="white"
    )

    buffer.seek(0)

    with col:
        st.download_button(
            label=f"Download {fmt.upper()}",
            data=buffer,
            file_name=f"math_in_bloom_{alpha:.6f}.{fmt}",
            mime=mime
        )