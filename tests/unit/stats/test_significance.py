# ================================================================
# 0. Section: Imports
# ================================================================
import pytest

from nr_style.stats import p_to_stars


# ================================================================
# 1. Section: Tests
# ================================================================
@pytest.mark.unit
@pytest.mark.parametrize(
    ("p", "stars"),
    [(0.0009, "***"), (0.001, "**"), (0.01, "*"), (0.05, "ns"), (1.0, "ns")],
)
def test_p_to_stars_thresholds(p, stars):
    assert p_to_stars(p) == stars
