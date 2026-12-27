# ================================================================
# 0. Section: Imports
# ================================================================
from pathlib import Path

from matplotlib import style

from .fonts import init_fonts
from .registry import init_colormaps, init_colors

STYLESHEET = (
    Path(__file__).resolve().parents[1]
    / "assets"
    / "stylesheets"
    / "nr_style_paper.mplstyle"
)


# ================================================================
# 1. Section: Functions
# ================================================================
def init_style() -> None:
    """Apply the NR style to every figure drawn from now on.

    `import nrstyle` already calls this. Call it yourself only after something
    resets matplotlib, such as `matplotlib.rcdefaults()` or another stylesheet.

    Examples:
        >>> import matplotlib
        >>> import nrstyle
        >>> matplotlib.rcdefaults()
        >>> nrstyle.init_style()
    """
    init_fonts()

    # The stylesheet names our colors and colormaps, so they go first
    init_colors()
    init_colormaps()

    style.use(STYLESHEET)
