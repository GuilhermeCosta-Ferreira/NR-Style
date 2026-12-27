<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/banner_dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/images/banner_light.svg">
    <img alt="NR-Style logo" src="docs/images/banner_light.svg" width="300px">
  </picture>
</div>

<h1 align='center'>
    NR-Style: Make NR-like plots easily
</h1>

<div align="center">
    <img src="https://shields.io/badge/python-3.14-blue?logo=python&style=flat" alt="Python">
    <img src="https://shields.io/badge/latest-v0.0.0-blue?&style=flat" alt="Version">
    <img src="https://shields.io/badge/Package_Manager-poetry-green?logo=poetry&style=flat" alt="Poetry">
    <img src="https://shields.io/badge/code_style-black-black?&style=flat" alt="Formatter">
    <img src="https://shields.io/badge/linting-pylint-yellow?&style=flat" alt="Linter">
</div>

---

# Introduction

Did you ever had some cool data and wanted to show it like some cool papers do? This package will help you on this! It simplifies to just an one liner that can make you some cool plots! It also comes with it's own plotting functions!

# Installation

NR-Style installs straight from GitHub. It needs Python 3.14 or newer, and with Poetry your own project has to require that too.

With pip:

```bash
pip install "git+https://github.com/GuilhermeCosta-Ferreira/NR-Style.git"
```

With Poetry:

```bash
poetry add "git+https://github.com/GuilhermeCosta-Ferreira/NR-Style.git"
```

To pick a branch, tag or commit, add it at the end of the address, after `@` for pip or `#` for Poetry:

```bash
pip install "git+https://github.com/GuilhermeCosta-Ferreira/NR-Style.git@main"
poetry add "git+https://github.com/GuilhermeCosta-Ferreira/NR-Style.git#main"
```

To update later:

```bash
pip install --force-reinstall --no-deps "git+https://github.com/GuilhermeCosta-Ferreira/NR-Style.git"
poetry update nrstyle
```

# Usage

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

To see the style on fake data, run `poetry run python scripts/sample_plots.py`. The figures land in `outputs/`.

# Structure

| Submodule | What it holds |
| --- | --- |
| `style` | Applies everything to matplotlib: fonts, names, stylesheet |
| `color` | Palette and color conversions |
| `colormaps` | Gradient builders and the ready-made colormaps |
| `images` | Background removal for image files |
| `stats` | Significance stars |
| `plots` | Custom plot functions |
| `assets` | Font files and the stylesheet |

`color`, `colormaps` and `stats` hold the logic. Only `style` changes matplotlib's global state, and only `images` reads or writes your files.

A new color goes in `color/palette.py`, in `NAMED_COLORS`. A new colormap goes in `colormaps/presets.py`, in `REGISTERED_COLORMAPS`. Both are picked up on import.

# Development

`make dev` runs black, pylint, pyright and the tests. `plots` is excluded from the first three for now.

[docs/review_table.md](docs/review_table.md) tracks which files a person has reviewed.
