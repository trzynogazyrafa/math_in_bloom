import matplotlib.pyplot as plt


def draw_pattern(x, y, size=40, marker="o"):
    fig, ax = plt.subplots(figsize=(8, 8))

    ax.scatter(
        x, y,
        s=size,
        marker=marker,
        facecolors="white",
        edgecolors="black",
        linewidths=1
    )

    ax.set_aspect("equal")
    ax.axis("off")

    return fig