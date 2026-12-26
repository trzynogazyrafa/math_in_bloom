from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

from generator import generate_points
from visualization import draw_pattern

Path("examples").mkdir(exist_ok=True)

patterns = {
    "rotation_025": 1 / 4,
    "rotation_0245": 0.245,
    "rotation_0333": 1 / 3,
    "rotation_0407": 0.407,
    "golden_angle": (3 - np.sqrt(5)) / 2,
    "pi_rotation": np.pi - 3
}

for name, alpha in patterns.items():

    x, y = generate_points(alpha, n_points=400)

    fig = draw_pattern(x, y, size=20)

    fig.savefig(
        f"examples/{name}.png",
        dpi=200,
        bbox_inches="tight",
        facecolor="white"
    )

    plt.close(fig)