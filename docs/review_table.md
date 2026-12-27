# Review table

Tracks which files a person has read and approved.

- **Checked**: put an `x` once you have reviewed the file. Only people fill this column, never an AI tool.
- **Commit**: the short hash of the commit you reviewed. If the file has changed since that commit, the check no longer counts.

`__init__.py` files, the font binaries and `poetry.lock` are left out.

## `style`

| File | Checked | Commit |
| --- | --- | --- |
| [fonts.py](../src/nrstyle/style/fonts.py) |  |  |
| [initializer.py](../src/nrstyle/style/initializer.py) |  |  |
| [registry.py](../src/nrstyle/style/registry.py) |  |  |

## `color`

| File | Checked | Commit |
| --- | --- | --- |
| [alpha_color.py](../src/nrstyle/color/alpha_color.py) |  |  |
| [conversion.py](../src/nrstyle/color/conversion.py) |  |  |
| [palette.py](../src/nrstyle/color/palette.py) |  |  |

## `colormaps`

| File | Checked | Commit |
| --- | --- | --- |
| [gradients.py](../src/nrstyle/colormaps/gradients.py) |  |  |
| [presets.py](../src/nrstyle/colormaps/presets.py) |  |  |
| [preview.py](../src/nrstyle/colormaps/preview.py) |  |  |

## `images`

| File | Checked | Commit |
| --- | --- | --- |
| [background.py](../src/nrstyle/images/background.py) |  |  |

## `stats`

| File | Checked | Commit |
| --- | --- | --- |
| [significance.py](../src/nrstyle/stats/significance.py) |  |  |

## `plots`

| File | Checked | Commit |
| --- | --- | --- |
| [labeled_plot.py](../src/nrstyle/plots/labeled_plot.py) |  |  |
| [line_plots.py](../src/nrstyle/plots/line_plots.py) |  |  |
| [PlotSettings.py](../src/nrstyle/plots/PlotSettings.py) |  |  |
| [bar_plot/bar_helpers.py](../src/nrstyle/plots/bar_plot/bar_helpers.py) |  |  |
| [bar_plot/bar_plot.py](../src/nrstyle/plots/bar_plot/bar_plot.py) |  |  |
| [bar_plot/stat_bar_plot.py](../src/nrstyle/plots/bar_plot/stat_bar_plot.py) |  |  |
| [features/grad_bar.py](../src/nrstyle/plots/features/grad_bar.py) |  |  |
| [features/legend.py](../src/nrstyle/plots/features/legend.py) |  |  |

## `assets`

| File | Checked | Commit |
| --- | --- | --- |
| [stylesheets/nr_style_paper.mplstyle](../src/nrstyle/assets/stylesheets/nr_style_paper.mplstyle) |  |  |

## Boilerplate

| File | Checked | Commit |
| --- | --- | --- |
| [pyproject.toml](../pyproject.toml) |  |  |
| [Makefile](../Makefile) |  |  |
| [.gitignore](../.gitignore) |  |  |

## `tests`

| File | Checked | Commit |
| --- | --- | --- |
| [integration/images/test_background.py](../tests/integration/images/test_background.py) |  |  |
| [integration/style/test_initializer.py](../tests/integration/style/test_initializer.py) |  |  |
| [unit/color/test_alpha_color.py](../tests/unit/color/test_alpha_color.py) |  |  |
| [unit/color/test_conversion.py](../tests/unit/color/test_conversion.py) |  |  |
| [unit/colormaps/test_gradients.py](../tests/unit/colormaps/test_gradients.py) |  |  |
| [unit/colormaps/test_presets.py](../tests/unit/colormaps/test_presets.py) |  |  |
| [unit/stats/test_significance.py](../tests/unit/stats/test_significance.py) |  |  |
