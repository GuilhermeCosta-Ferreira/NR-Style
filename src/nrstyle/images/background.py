# ================================================================
# 0. Section: Imports
# ================================================================
from pathlib import Path

import cv2
import numpy as np

NO_ALPHA_FORMATS = {".jpg", ".jpeg"}


# ================================================================
# 1. Section: Functions
# ================================================================
def remove_color_for_background(
    image_path: str | Path, output_path: str | Path, color_threshold: int = 240
) -> None:
    if Path(output_path).suffix.lower() in NO_ALPHA_FORMATS:
        raise ValueError(f"JPEG cannot store transparency, use PNG: {output_path}")

    img = cv2.imread(str(image_path), cv2.IMREAD_UNCHANGED)
    if img is None:
        raise OSError(f"Could not read image: {image_path}")

    if img.ndim == 2:
        img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGRA)
    elif img.shape[2] == 3:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)

    # The threshold is on a 0-255 scale, 16-bit images go up to 65535
    scale = 257 if img.dtype == np.uint16 else 1
    mask = np.all(img[:, :, :3] >= color_threshold * scale, axis=2)
    img[mask, 3] = 0

    if not cv2.imwrite(str(output_path), img):
        raise OSError(f"Could not write image: {output_path}")
