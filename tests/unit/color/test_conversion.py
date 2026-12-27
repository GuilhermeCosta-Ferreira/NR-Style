# ================================================================
# 0. Section: Imports
# ================================================================
import pytest

from nr_style.color import change_lighness, hex2rgb


# ================================================================
# 1. Section: Tests
# ================================================================
@pytest.mark.unit
@pytest.mark.parametrize("code", ["#FF0000", "FF0000", "#F00", "red", (1.0, 0.0, 0.0)])
def test_hex2rgb_reads_every_color_format(code):
    assert hex2rgb(code) == (1.0, 0.0, 0.0)


@pytest.mark.unit
@pytest.mark.parametrize(("factor", "expected"), [(-2, 0.0), (2, 1.0)])
def test_lightness_stays_in_range(factor, expected):
    assert change_lighness("#331111", factor) == pytest.approx((expected,) * 3)
