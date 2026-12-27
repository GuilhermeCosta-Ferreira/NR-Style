# ================================================================
# 0. Section: Imports
# ================================================================
import subprocess
import sys

import matplotlib
import pytest
from matplotlib import font_manager
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure

from nr_style import init_style
from nr_style.style.fonts import FONTS_DIR


# ================================================================
# 1. Section: Tests
# ================================================================
@pytest.mark.integration
def test_import_applies_the_style_from_any_folder(tmp_path):
    code = (
        "import nr_style, matplotlib as mpl;"
        "print(mpl.rcParams['image.cmap'], mpl.rcParams['font.family'][0])"
    )
    result = subprocess.run(
        [sys.executable, "-c", code],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=True,
    )

    assert result.stdout.split() == ["nr_cmap", "Diagramm"]


@pytest.mark.integration
def test_init_style_can_run_again_after_a_reset():
    matplotlib.rcdefaults()
    init_style()

    assert matplotlib.rcParams["image.cmap"] == "nr_cmap"


@pytest.mark.integration
def test_every_bundled_font_is_registered_once():
    init_style()
    registered = [font.fname for font in font_manager.fontManager.ttflist]
    assert {str(path) for path in FONTS_DIR.rglob("*.ttf")} <= set(registered)

    init_style()
    assert len(font_manager.fontManager.ttflist) == len(registered)


@pytest.mark.integration
def test_greek_letters_have_glyphs():
    init_style()
    fig = Figure()
    fig.text(0.5, 0.5, "Δ α β γ μ σ Ω")

    # Missing glyphs warn, and pytest turns warnings into errors
    FigureCanvasAgg(fig).draw()
