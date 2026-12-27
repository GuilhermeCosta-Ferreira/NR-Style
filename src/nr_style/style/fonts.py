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
    for weight in ("Light", "Regular", "Bold"):
        path = FONTS_DIR / "Diagramm" / "TTF" / f"Diagramm-{weight}.ttf"
        font_manager.fontManager.addfont(path)
