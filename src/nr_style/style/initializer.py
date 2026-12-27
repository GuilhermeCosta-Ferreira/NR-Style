# ================================================================
# 0. Section: Imports
# ================================================================
from matplotlib import pyplot as plt

from .fonts import init_fonts
from .registry import init_colormaps, init_colors


# ================================================================
# 1. Section: Functions
# ================================================================
def init_style() -> None:
    init_fonts()

    # The stylesheet names our colors and colormaps, so they go first
    init_colors()
    init_colormaps()

    plt.style.use("src/nr_style/assets/stylesheets/nr_style_paper.mplstyle")
