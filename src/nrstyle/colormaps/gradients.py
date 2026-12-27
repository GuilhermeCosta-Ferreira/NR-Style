# ================================================================
# 0. Section: Imports
# ================================================================
import numpy as np
from matplotlib.colors import Colormap, LinearSegmentedColormap

from ..color import AlphaColor, hex2rgb


# ================================================================
# 1. Section: Functions
# ================================================================
def bi_colormap(
    cmap_name: str,
    color_1: str | tuple,
    color_2: str | tuple,
    n_bins: int = 256,
) -> LinearSegmentedColormap:
    colors = [hex2rgb(color_1), hex2rgb(color_2)]
    return LinearSegmentedColormap.from_list(cmap_name, colors, N=n_bins)


def tri_colormap(
    cmap_name: str,
    color_1: str | tuple,
    color_2: str | tuple,
    color_3: str | tuple,
    n_bins: int = 256,
) -> LinearSegmentedColormap:
    colors = [hex2rgb(color_1), hex2rgb(color_2), hex2rgb(color_3)]
    return LinearSegmentedColormap.from_list(cmap_name, colors, N=n_bins)


def tri_alpha_colormap(
    color_1: AlphaColor,
    color_2: AlphaColor,
    color_3: AlphaColor,
    n_bins: int = 256,
    cmap_name: str = "tri_alpha_cmap",
) -> LinearSegmentedColormap:
    colors = [color_1.rgba, color_2.rgba, color_3.rgba]
    return LinearSegmentedColormap.from_list(cmap_name, colors, N=n_bins)


def transparent_to_color_cmap(
    ending_color: str,
    starting_color: str = "#FFFFFF",
    n_bins: int = 256,
    cmap_name: str = "transparent_to_color",
) -> LinearSegmentedColormap:
    # Only the start is transparent, its RGB still tints the low values
    colors = [(*hex2rgb(starting_color)[:3], 0), hex2rgb(ending_color)]
    return LinearSegmentedColormap.from_list(cmap_name, colors, N=n_bins)


def pick_colors(color_map: Colormap, n_colors: int) -> np.ndarray:
    return color_map(np.linspace(0, 1, n_colors))
