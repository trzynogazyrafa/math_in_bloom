import matplotlib.pyplot as plt


def draw_pattern(x, y, size=40):
    fig, ax = plt.subplots(figsize=(8, 8))

    ax.scatter(
        x, y,
        s=size,
        facecolors="white",
        edgecolors="black"
    )

    ax.set_aspect("equal")
    ax.axis("off")

    return fig