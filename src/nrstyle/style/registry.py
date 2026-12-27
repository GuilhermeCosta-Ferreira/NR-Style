# ================================================================
# 0. Section: Imports
# ================================================================
from matplotlib import colormaps
from matplotlib.colors import get_named_colors_mapping

from ..color import NAMED_COLORS
from ..colormaps import REGISTERED_COLORMAPS


# ================================================================
# 1. Section: Functions
# ================================================================
def init_colors() -> None:
    get_named_colors_mapping().update(NAMED_COLORS)


def init_colormaps() -> None:
    for cmap in REGISTERED_COLORMAPS:
        if cmap.name not in colormaps:
            colormaps.register(cmap)
