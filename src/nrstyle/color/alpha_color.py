# ================================================================
# 0. Section: Imports
# ================================================================
from dataclasses import dataclass

from .conversion import hex2rgb


# ================================================================
# 1. Section: Classes
# ================================================================
@dataclass(frozen=True)
class AlphaColor:
    """A color with its own transparency, used to build `tri_alpha_colormap`.

    Attributes:
        alpha: Opacity, from 0 (invisible) to 1 (solid).
    """

    hex_color: str
    alpha: float = 1.0

    @property
    def rgba(self) -> tuple[float, ...]:
        return (*hex2rgb(self.hex_color), self.alpha)
