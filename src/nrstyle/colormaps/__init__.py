from .gradients import (
    bi_colormap,
    pick_colors,
    transparent_to_color_cmap,
    tri_alpha_colormap,
    tri_colormap,
)
from .presets import (
    REGISTERED_COLORMAPS,
    alpha_black_blue_cmap_256,
    alpha_black_red_cmap_256,
    alpha_blue_cmap_256,
    alpha_red_cmap_256,
    nr_bi_cmap,
    nr_cmap,
    rbb_trimap,
    rgb_trimap,
    rwb_trimap,
    t_rgb_map,
)
from .preview import show_colormap

__all__ = [
    "REGISTERED_COLORMAPS",
    "alpha_black_blue_cmap_256",
    "alpha_black_red_cmap_256",
    "alpha_blue_cmap_256",
    "alpha_red_cmap_256",
    "bi_colormap",
    "nr_bi_cmap",
    "nr_cmap",
    "pick_colors",
    "rbb_trimap",
    "rgb_trimap",
    "rwb_trimap",
    "show_colormap",
    "t_rgb_map",
    "transparent_to_color_cmap",
    "tri_alpha_colormap",
    "tri_colormap",
]
