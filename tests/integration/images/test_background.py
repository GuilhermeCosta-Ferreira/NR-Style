# ================================================================
# 0. Section: Imports
# ================================================================
import cv2
import numpy as np
import pytest

from nr_style.images import remove_color_for_background


# ================================================================
# 1. Section: Tests
# ================================================================
@pytest.mark.integration
@pytest.mark.parametrize(
    ("shape", "dtype", "white", "grey"),
    [
        ((1, 2, 3), np.uint8, 255, 100),
        ((1, 2), np.uint8, 255, 100),
        ((1, 2, 3), np.uint16, 65535, 30000),
    ],
)
def test_only_white_turns_transparent(tmp_path, shape, dtype, white, grey):
    image = np.full(shape, grey, dtype)
    image[0, 0] = white
    source, target = tmp_path / "in.png", tmp_path / "out.png"
    cv2.imwrite(str(source), image)

    remove_color_for_background(source, target)

    result = cv2.imread(str(target), cv2.IMREAD_UNCHANGED)
    assert result is not None
    assert result[0, :, 3].tolist() == [0, np.iinfo(dtype).max]


@pytest.mark.integration
def test_unreadable_unwritable_and_jpeg_paths_raise(tmp_path):
    source = tmp_path / "in.png"
    cv2.imwrite(str(source), np.zeros((2, 2, 3), np.uint8))

    with pytest.raises(OSError, match="read"):
        remove_color_for_background(tmp_path / "missing.png", tmp_path / "out.png")
    with pytest.raises(OSError, match="write"):
        remove_color_for_background(source, tmp_path / "missing" / "out.png")
    with pytest.raises(ValueError, match="JPEG"):
        remove_color_for_background(source, tmp_path / "out.jpg")
