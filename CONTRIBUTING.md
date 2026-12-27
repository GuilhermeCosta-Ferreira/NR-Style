# Contributing

## Usage

```python
import nrstyle
from matplotlib import pyplot as plt

plt.plot([1, 2, 3])
plt.show()
```

The import is all you need. It loads the Diagramm font, registers the colors and colormaps, and applies the stylesheet to every figure you draw afterwards. If something resets the style, `nrstyle.init_style()` puts it back.

These names then work anywhere matplotlib takes a color or a colormap:

| Kind | Names |
| --- | --- |
| Colors | `NR_RED`, `NR_LIGHT_RED`, `NR_BLUE`, `NR_DARK_BLUE`, `NR_GREY`, `NR_DARK_BG` |
| Colormaps | `nr_cmap` (default), `nr_bi_cmap`, `nr_red_transparent`, `nr_blue_transparent` |

To see the style on fake data, run `poetry run python scripts/sample_plots.py`. The figures land in `outputs/`. The script also redraws the color and colormap figures of the README, so run it again after changing either.

## Development

`make dev` runs black, pylint, pyright and the tests. `plots` is excluded from the first three for now.

[docs/review_table.md](docs/review_table.md) tracks which files a person has reviewed.
