# ================================================================
# 0. Section: Imports
# ================================================================
from dataclasses import dataclass

from .conversion import hex2rgb


# ================================================================
# 1. Section: Classes
# ================================================================
@dataclass
class AlphaColor:
    def __init__(self, hex_color: str, alpha: float = 1.0):
        self.r, self.g, self.b = hex2rgb(hex_color)
        self.a = alpha
