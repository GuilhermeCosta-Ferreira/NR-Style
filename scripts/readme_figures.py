# ================================================================
# 0. Section: Imports
# ================================================================
from collections.abc import Sequence
from pathlib import Path

from matplotlib.colors import to_hex

from nrstyle.color import NAMED_COLORS
from nrstyle.colormaps import REGISTERED_COLORMAPS, pick_colors

IMAGES_DIR = Path(__file__).resolve().parents[1] / "docs" / "images"
HEIGHT = 28
COLOR_WIDTH = 120
COLORMAP_WIDTH = 280

# The faint outline keeps dark and white areas visible on any GitHub theme
SVG = """\
<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" \
viewBox="0 0 {width} {height}">
<linearGradient id="fill">
{stops}
</linearGradient>
<rect x="0.5" y="0.5" width="{inner_width}" height="{inner_height}" rx="6" \
fill="url(#fill)" stroke="#808080" stroke-opacity="0.5"/>
</svg>
"""


# ================================================================
# 1. Section: Functions
# ================================================================
def main() -> None:
    for name, code in NAMED_COLORS.items():
        _save(f"colors/{name.lower()}", [(code, 1.0)], COLOR_WIDTH)

    for cmap in REGISTERED_COLORMAPS:
        colors = [(to_hex(rgba), rgba[3]) for rgba in pick_colors(cmap, 33)]
        _save(f"colormaps/{cmap.name}", colors, COLORMAP_WIDTH)


# ──────────────────────────────────────────────────────
# 1.1 Subsection: Helper Functions
# ──────────────────────────────────────────────────────
def _save(name: str, colors: Sequence[tuple[str, float]], width: int) -> None:
    last = max(len(colors) - 1, 1)
    stops = "\n".join(
        f'<stop offset="{index / last:.4g}" stop-color="{color}" '
        f'stop-opacity="{alpha:.3g}"/>'
        for index, (color, alpha) in enumerate(colors)
    )
    svg = SVG.format(
        width=width,
        height=HEIGHT,
        inner_width=width - 1,
        inner_height=HEIGHT - 1,
        stops=stops,
    )

    path = IMAGES_DIR / f"{name}.svg"
    path.parent.mkdir(exist_ok=True)
    path.write_text(svg)


# ================================================================
# 2. Section: Main
# ================================================================
if __name__ == "__main__":
    main()
