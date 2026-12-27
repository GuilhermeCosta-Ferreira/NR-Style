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
    """Open a figure with the colormap drawn as a strip.

    Args:
        cmap: Colormap, or the name of a registered one.
        n: Number of color steps to draw.

    Raises:
        ValueError: If no colormap is registered under that name.

    Examples:
        >>> show_colormap("nr_cmap")  # doctest: +SKIP
    """
    gradient = np.linspace(0, 1, n).reshape(1, -1)

    plt.figure(figsize=(6, 1.2))
    plt.imshow(gradient, aspect="auto", cmap=cmap)
    plt.axis("off")
    plt.show()
