import numpy as np


def generate_points(alpha, n_points, c=1, p=0.5):
    n = np.arange(1, n_points + 1)

    theta = 2 * np.pi * n * alpha
    r = c * n**p

    x = r * np.cos(theta)
    y = r * np.sin(theta)

    return x, y