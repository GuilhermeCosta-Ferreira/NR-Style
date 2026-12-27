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
    """Make the white background of an image transparent and save the result.

    Use it before placing an image on a colored figure or slide. A pixel turns
    transparent when its red, green and blue values all reach the threshold, so
    white areas inside the subject disappear too.

    Args:
        image_path: Image to read, in color or grayscale, 8-bit or 16-bit.
        output_path: Where to save it. Use a format with transparency, like PNG.
        color_threshold: Lowest value that counts as white, on a 0 to 255 scale
            even for 16-bit images. Lower it if a pale halo remains.

    Raises:
        ValueError: If `output_path` is a JPEG, which cannot store transparency.
        OSError: If the image cannot be read, or the result cannot be written.
        cv2.error: If `output_path` has no extension, or one OpenCV cannot write.

    Examples:
        >>> remove_color_for_background("cell.png", "cell_clear.png")  # doctest: +SKIP
    """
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
