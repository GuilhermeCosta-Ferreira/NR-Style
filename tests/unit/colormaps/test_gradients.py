# ================================================================
# 0. Section: Imports
# ================================================================
import pytest

from nr_style.color import NR_BLUE, NR_RED, AlphaColor, hex2rgb
from nr_style.colormaps import (
    pick_colors,
    transparent_to_color_cmap,
    tri_alpha_colormap,
    tri_colormap,
)


# ================================================================
# 1. Section: Tests
# ================================================================
@pytest.mark.unit
def test_transparent_cmap_fades_in():
    cmap = transparent_to_color_cmap(NR_RED)

    assert cmap(0.0)[3] == 0
    assert cmap(1.0) == pytest.approx((*hex2rgb(NR_RED), 1.0))


@pytest.mark.unit
def test_tri_colormap_hits_both_ends():
    first, last = pick_colors(tri_colormap("test", NR_RED, "#000", NR_BLUE), 2)

    assert first[:3] == pytest.approx(hex2rgb(NR_RED))
    assert last[:3] == pytest.approx(hex2rgb(NR_BLUE))


@pytest.mark.unit
def test_tri_alpha_colormap_rejects_misspelled_options():
    color = AlphaColor(NR_RED)

    assert tri_alpha_colormap(color, color, color, n_bins=8).N == 8
    with pytest.raises(TypeError):
        tri_alpha_colormap(color, color, color, bins=8)  # type: ignore[call-arg]
