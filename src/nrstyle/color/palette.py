# ================================================================
# 0. Section: Imports
# ================================================================
from .alpha_color import AlphaColor

# ================================================================
# 1. Section: Colors
# ================================================================
NR_RED = "#E63946"
NR_LIGHT_RED = "#FE8E95"
NR_GREY = "#C0C2C3"
NR_DARK_BG = "#141414"
NR_BLUE = "#19D2C5"
NR_DARK_BLUE = "#12988E"

# Names usable as any matplotlib color once the style is on
NAMED_COLORS = {
    "NR_RED": NR_RED,
    "NR_LIGHT_RED": NR_LIGHT_RED,
    "NR_GREY": NR_GREY,
    "NR_DARK_BG": NR_DARK_BG,
    "NR_BLUE": NR_BLUE,
    "NR_DARK_BLUE": NR_DARK_BLUE,
}

# ──────────────────────────────────────────────────────
# 1.1 Subsection: Alpha Versions
# ──────────────────────────────────────────────────────
ALPHA_NR_RED = AlphaColor(NR_RED, alpha=0.5)
ALPHA_NR_GREY = AlphaColor(NR_GREY, alpha=0)
ALPHA_NR_BLUE = AlphaColor(NR_BLUE, alpha=0.5)
