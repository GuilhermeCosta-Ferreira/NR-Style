# ================================================================
# 0. Section: Imports
# ================================================================
import pytest
from matplotlib.colors import Colormap

from nr_style.colormaps import presets


# ================================================================
# 1. Section: Tests
# ================================================================
@pytest.mark.unit
def test_presets_have_unique_names():
    names = [v.name for v in vars(presets).values() if isinstance(v, Colormap)]

    assert len(names) == 10
    assert len(set(names)) == len(names)
