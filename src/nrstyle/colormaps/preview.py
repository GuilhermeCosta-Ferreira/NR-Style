# ================================================================
# 0. Section: Imports
# ================================================================
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.colors import Colormap


# ================================================================
# 1. Section: Functions
# ================================================================
def show_colormap(cmap: str | Colormap, n: int = 256) -> None:
    gradient = np.linspace(0, 1, n).reshape(1, -1)

    plt.figure(figsize=(6, 1.2))
    plt.imshow(gradient, aspect="auto", cmap=cmap)
    plt.axis("off")
    plt.show()
