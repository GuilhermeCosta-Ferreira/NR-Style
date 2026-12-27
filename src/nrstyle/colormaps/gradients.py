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
    """Build a colormap that blends from one color to another.

    The middle is a plain mix of both colors. Use `tri_colormap` when the middle
    value needs a color of its own.

    Args:
        cmap_name: Name stored in the colormap, needed if you register it.
        color_1: Color of the lowest value.
        color_2: Color of the highest value.
        n_bins: Number of color steps.

    Examples:
        >>> cmap = bi_colormap("grey_to_red", "#C0C2C3", "#E63946")
    """
    colors = [hex2rgb(color_1), hex2rgb(color_2)]
    return LinearSegmentedColormap.from_list(cmap_name, colors, N=n_bins)


def tri_colormap(
    cmap_name: str,
    color_1: str | tuple,
    color_2: str | tuple,
    color_3: str | tuple,
    n_bins: int = 256,
) -> LinearSegmentedColormap:
    """Build a colormap that blends through three colors.

    Use it for data with a meaningful middle, such as a change around zero. Set
    `vmin` and `vmax` to opposite values so that zero lands on `color_2`.

    Args:
        cmap_name: Name stored in the colormap, needed if you register it.
        color_1: Color of the lowest value.
        color_2: Color of the middle value.
        color_3: Color of the highest value.
        n_bins: Number of color steps.

    Examples:
        >>> cmap = tri_colormap("red_white_blue", "#E63946", "#FFFFFF", "#19D2C5")
    """
    colors = [hex2rgb(color_1), hex2rgb(color_2), hex2rgb(color_3)]
    return LinearSegmentedColormap.from_list(cmap_name, colors, N=n_bins)


def tri_alpha_colormap(
    color_1: AlphaColor,
    color_2: AlphaColor,
    color_3: AlphaColor,
    n_bins: int = 256,
    cmap_name: str = "tri_alpha_cmap",
) -> LinearSegmentedColormap:
    """Build a three-color colormap where each color has its own transparency.

    Use it to lay a map over an image. With an invisible middle color, only the
    lowest and highest values cover what is underneath.

    Args:
        color_1: Color of the lowest value.
        color_2: Color of the middle value.
        color_3: Color of the highest value.
        n_bins: Number of color steps.
        cmap_name: Name stored in the colormap, needed if you register it.

    Examples:
        >>> red = AlphaColor("#E63946", alpha=0.5)
        >>> clear = AlphaColor("#C0C2C3", alpha=0)
        >>> blue = AlphaColor("#19D2C5", alpha=0.5)
        >>> cmap = tri_alpha_colormap(red, clear, blue)
    """
    colors = [color_1.rgba, color_2.rgba, color_3.rgba]
    return LinearSegmentedColormap.from_list(cmap_name, colors, N=n_bins)


def transparent_to_color_cmap(
    ending_color: str,
    starting_color: str = "#FFFFFF",
    n_bins: int = 256,
    cmap_name: str = "transparent_to_color",
) -> LinearSegmentedColormap:
    """Build a colormap that fades in from invisible to a solid color.

    Use it to overlay a signal on an image, so that low values leave the image
    visible.

    Args:
        ending_color: Solid color of the highest value.
        starting_color: Tint of the low values as they fade in. The lowest value
            itself is invisible.
        n_bins: Number of color steps.
        cmap_name: Name stored in the colormap, needed if you register it.

    Examples:
        >>> cmap = transparent_to_color_cmap("#E63946", cmap_name="fade_to_red")
        >>> float(cmap(0.0)[3]), float(cmap(1.0)[3])
        (0.0, 1.0)
    """
    # Only the start is transparent, its RGB still tints the low values
    colors = [(*hex2rgb(starting_color)[:3], 0), hex2rgb(ending_color)]
    return LinearSegmentedColormap.from_list(cmap_name, colors, N=n_bins)


def pick_colors(color_map: Colormap, n_colors: int) -> np.ndarray:
    """Take evenly spaced colors from a colormap, including both ends.

    Use it to color a series of lines or bars that have an order, such as weeks.

    Returns:
        One RGBA row per color, with values from 0 to 1.

    Examples:
        >>> from nrstyle.colormaps import nr_cmap
        >>> pick_colors(nr_cmap, 5).shape
        (5, 4)
    """
    return color_map(np.linspace(0, 1, n_colors))
