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

[CONTRIBUTING.md](CONTRIBUTING.md) explains how to use the package once it is installed, and how to work on it.

# Colors and colormaps

After the import, matplotlib knows these colors by name, as in `color="NR_RED"`:

![The six named colors with their hex codes](docs/images/named_colors.png)

Four of the colormaps also work by name. The others are imported from `nrstyle.colormaps`. Checkers mark where a colormap is transparent.

![The ten colormaps drawn as strips](docs/images/colormaps.png)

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
