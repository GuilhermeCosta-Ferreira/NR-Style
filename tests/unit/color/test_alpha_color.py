# ================================================================
# 0. Section: Imports
# ================================================================
import pytest

from nr_style.color import NR_BLUE, NR_RED, AlphaColor


# ================================================================
# 1. Section: Tests
# ================================================================
@pytest.mark.unit
def test_different_colors_are_not_equal():
    assert AlphaColor(NR_RED) != AlphaColor(NR_BLUE)
    assert AlphaColor(NR_RED, alpha=0.5) != AlphaColor(NR_RED)
    assert AlphaColor(NR_RED) == AlphaColor(NR_RED)


@pytest.mark.unit
def test_rgba_appends_alpha():
    assert AlphaColor("#FF0000", alpha=0.5).rgba == (1.0, 0.0, 0.0, 0.5)
