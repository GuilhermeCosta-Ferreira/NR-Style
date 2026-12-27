# Contributing

## Usage

```python
import nrstyle
from matplotlib import pyplot as plt

plt.plot([1, 2, 3])
plt.show()
```

The import is all you need. It loads the Diagramm font, registers the colors and colormaps, and applies the stylesheet to every figure you draw afterwards. If something resets the style, `nrstyle.init_style()` puts it back.

Matplotlib then takes every NR color and colormap by name. The [README](README.md#colors-and-colormaps) shows them all.

To see the style on fake data, run `poetry run python scripts/sample_plots.py`. The figures land in `outputs/`.

## Development

`make dev` runs black, pylint, pyright and the tests. `plots` is excluded from the first three for now.

After changing a color or colormap, run `poetry run python scripts/readme_figures.py` to redraw its image, and update the tables in the README.

[docs/review_table.md](docs/review_table.md) tracks which files a person has reviewed.
