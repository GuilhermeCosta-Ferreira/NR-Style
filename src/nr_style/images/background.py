# ================================================================
# 0. Section: Imports
# ================================================================
from typing import cast

import cv2
import numpy as np
from cv2.typing import MatLike


# ================================================================
# 1. Section: Functions
# ================================================================
def remove_color_for_background(
    image_path: str, output_path: str, color_threshold: int = 240
) -> None:
    img = cast(MatLike, cv2.imread(image_path, cv2.IMREAD_UNCHANGED))

    if img.shape[2] == 3:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2BGRA)

    mask = np.all(img[:, :, :3] >= color_threshold, axis=2)
    img[mask, 3] = 0

    cv2.imwrite(output_path, img)
