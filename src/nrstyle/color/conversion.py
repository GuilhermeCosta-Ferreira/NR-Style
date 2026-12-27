# ================================================================
# 0. Section: Imports
# ================================================================
import colorsys
import re

import matplotlib.colors as mcolors


# ================================================================
# 1. Section: Functions
# ================================================================
def hex2rgb(hex_color: str | tuple) -> tuple:
    if isinstance(hex_color, tuple):
        return hex_color

    # Matplotlib only reads hex codes that start with "#"
    if re.fullmatch(r"[0-9a-fA-F]{6}", hex_color):
        hex_color = f"#{hex_color}"
    return mcolors.to_rgb(hex_color)


def change_lighness(
    color: str | tuple, factor: float = 0.1
) -> tuple[float, float, float]:
    r, g, b = mcolors.to_rgb(color)
    h, light, s = colorsys.rgb_to_hls(r, g, b)
    light = min(1.0, max(0.0, light + factor))
    return colorsys.hls_to_rgb(h, light, s)
