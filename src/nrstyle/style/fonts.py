# ================================================================
# 0. Section: Imports
# ================================================================
from pathlib import Path

from matplotlib import font_manager

FONTS_DIR = Path(__file__).resolve().parents[1] / "assets" / "fonts"


# ================================================================
# 1. Section: Functions
# ================================================================
def init_fonts() -> None:
    manager = font_manager.fontManager
    registered = {font.fname for font in manager.ttflist}

    for path in sorted(FONTS_DIR.rglob("*.ttf")):
        if str(path) not in registered:
            manager.addfont(path)
