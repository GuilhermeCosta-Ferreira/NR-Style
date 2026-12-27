# ================================================================
# 0. Section: Imports
# ================================================================
from ..color import (
    ALPHA_NR_BLUE,
    ALPHA_NR_GREY,
    ALPHA_NR_RED,
    NR_BLUE,
    NR_GREY,
    NR_RED,
)
from .gradients import (
    bi_colormap,
    transparent_to_color_cmap,
    tri_alpha_colormap,
    tri_colormap,
)

# ================================================================
# 1. Section: Two-sided Colormaps
# ================================================================
nr_cmap = tri_colormap("nr_cmap", NR_RED, "#000000", NR_BLUE)
nr_bi_cmap = bi_colormap("nr_bi_cmap", NR_RED, NR_BLUE)
nr_red_white_blue = tri_colormap("nr_red_white_blue", NR_RED, "#FFFFFF", NR_BLUE)
nr_red_grey_blue = tri_colormap("nr_red_grey_blue", NR_RED, NR_GREY, NR_BLUE)

TWO_SIDED_COLORMAPS = (nr_cmap, nr_bi_cmap, nr_red_white_blue, nr_red_grey_blue)


# ================================================================
# 2. Section: Transparent Colormaps
# ================================================================
nr_red_transparent = transparent_to_color_cmap(NR_RED, cmap_name="nr_red_transparent")
nr_blue_transparent = transparent_to_color_cmap(
    NR_BLUE, cmap_name="nr_blue_transparent"
)
nr_black_red_transparent = transparent_to_color_cmap(
    NR_RED, "#000000", cmap_name="nr_black_red_transparent"
)
nr_black_blue_transparent = transparent_to_color_cmap(
    NR_BLUE, "#000000", cmap_name="nr_black_blue_transparent"
)
nr_red_blue_transparent = tri_alpha_colormap(
    ALPHA_NR_RED, ALPHA_NR_GREY, ALPHA_NR_BLUE, cmap_name="nr_red_blue_transparent"
)

TRANSPARENT_COLORMAPS = (
    nr_red_transparent,
    nr_blue_transparent,
    nr_black_red_transparent,
    nr_black_blue_transparent,
    nr_red_blue_transparent,
)


# ================================================================
# 3. Section: Registry
# ================================================================
# Usable by name as cmap="..." once the style is on
REGISTERED_COLORMAPS = TWO_SIDED_COLORMAPS + TRANSPARENT_COLORMAPS
