# ================================================================
# 0. Section: Imports
# ================================================================
from pathlib import Path

import numpy as np
from matplotlib import pyplot as plt
from matplotlib.axes import Axes
from matplotlib.colors import Colormap
from matplotlib.figure import Figure

import nr_style  # pylint: disable=unused-import
from nr_style.color import NAMED_COLORS
from nr_style.colormaps import presets

OUTPUT_DIR = Path(__file__).resolve().parents[1] / "outputs"
SEED = 646
WEIGHTS = (
    "Thin",
    "ExtraLight",
    "Light",
    "Regular",
    "Medium",
    "SemiBold",
    "Bold",
    "UltraBold",
    "Black",
)


# ================================================================
# 1. Section: Functions
# ================================================================
def pressure_traces(rng: np.random.Generator) -> Figure:
    fig, axes = plt.subplots(ncols=2, figsize=(10, 4.5), sharey=True)
    time = np.linspace(0, 90, 181)
    groups = (("SCI", "NR_GREY", 16.0), ("Treated", "NR_RED", 4.0))

    for ax, (name, group_color, gain) in zip(axes, groups):
        response = gain / (1 + np.exp(-(time - 38) / 4))
        gains = rng.normal(1, 0.2, size=(8, 1))
        traces = gains * response + _smooth_noise(rng, (8, time.size))

        ax.axvspan(30, 90, color="NR_GREY", alpha=0.25, linewidth=0)
        ax.plot(time, traces.T, color="NR_GREY", linewidth=1, alpha=0.6)
        ax.plot(time, traces.mean(axis=0), color=group_color, linewidth=3)
        ax.set(title=name, xlabel="Time (s)", xlim=(0, 90), xticks=[0, 30, 60, 90])

    axes[0].set_ylabel("Δ systolic pressure (mmHg)")
    return fig


def group_bars(rng: np.random.Generator) -> Figure:
    fig, ax = plt.subplots(figsize=(7, 5))
    weeks = np.arange(4)
    groups = (
        ("SCI", "NR_GREY", (19, 20, 18, 19)),
        ("Treated", "NR_RED", (19, 14, 9, 7)),
    )

    for shift, (name, group_color, means) in zip((-0.2, 0.2), groups):
        samples = rng.normal(means, 1.8, size=(6, 4))
        x = weeks + shift
        ax.bar(x, samples.mean(axis=0), 0.36, color=group_color, alpha=0.6, label=name)
        ax.errorbar(
            x,
            samples.mean(axis=0),
            samples.std(axis=0),
            fmt="none",
            ecolor="NR_DARK_BG",
            capsize=4,
        )
        jitter = rng.uniform(-0.07, 0.07, size=samples.shape)
        ax.scatter(x + jitter, samples, s=28, color=group_color, edgecolor="white")

    ax.set_xticks(weeks, ["Baseline", "Week 1", "Week 4", "Week 8"])
    ax.set(ylabel="Max Δ pressure (mmHg)", title="Severity over time (mean ± SD)")
    ax.legend(frameon=False, ncols=2, loc="upper right", bbox_to_anchor=(1, 1.02))
    ax.set_ylim(0, 28)
    return fig


def cell_clusters(rng: np.random.Generator) -> Figure:
    fig, ax = plt.subplots(figsize=(6, 5.5))
    clusters = (
        ("Vsx2", (-4, 2)),
        ("Calca", (3, 4)),
        ("Pvalb", (4, -3)),
        ("Chat", (-2, -4)),
    )

    for name, center in clusters:
        points = rng.normal(center, (1.1, 0.8), size=(500, 2))
        ax.scatter(*points.T, s=6, alpha=0.7, linewidth=0)
        ax.text(center[0], center[1] + 2.8, name, style="italic", size=16, ha="center")

    ax.set(xlabel="UMAP 1", ylabel="UMAP 2", title="Color cycle")
    ax.set(xticks=[], yticks=[], ylim=(-7.5, 8))
    return fig


def auc_ranking(rng: np.random.Generator) -> Figure:
    fig, ax = plt.subplots(figsize=(6, 5))
    names = [f"Neuron type {letter}" for letter in "HGFEDCBA"]
    auc = np.sort(rng.uniform(0.54, 0.68, size=len(names)))
    auc[-1] = 0.74
    colors = ["NR_GREY"] * (len(names) - 1) + ["NR_RED"]

    ax.hlines(names, 0.5, auc, color=colors, linewidth=2)
    ax.scatter(auc, names, color=colors, s=70, zorder=3)
    ax.text(auc[-1] + 0.012, len(names) - 1, f"{auc[-1]:.2f}", size=14, va="center")
    ax.set(xlabel="AUC", title="Cell-type ranking", xlim=(0.5, 0.8))
    return fig


def distributions(rng: np.random.Generator) -> Figure:
    fig, axes = plt.subplots(ncols=2, figsize=(10, 4.5))
    samples = [rng.normal(mean, 1, 400) for mean in (0, 2.5)]

    for values, name in zip(samples, ("Before", "After")):
        axes[0].hist(values, bins=30, alpha=0.7, label=name)
    axes[0].set(title="Histogram", xlabel="Score (σ)", ylabel="Count")
    axes[0].legend(frameon=False)

    axes[1].boxplot(samples, tick_labels=["Before", "After"], widths=0.5)
    axes[1].set(title="Boxplot", ylabel="Score (σ)")
    return fig


def heatmaps(rng: np.random.Generator) -> Figure:
    fig, axes = plt.subplots(ncols=3, figsize=(14, 4.4))
    grid = np.linspace(-3, 3, 120)
    xx, yy = np.meshgrid(grid, grid)
    left = np.exp(-((xx + 1) ** 2 + yy**2))
    right = np.exp(-((xx - 1) ** 2 + yy**2))
    noise = rng.normal(0, 0.03, size=xx.shape)

    limits = {"vmin": -1, "vmax": 1}
    image = axes[0].imshow(right - left + noise, **limits)
    fig.colorbar(image, ax=axes[0])
    axes[0].set_title("Default (nr_cmap)")

    image = axes[1].imshow(right - left + noise, cmap="nr_bi_cmap", **limits)
    fig.colorbar(image, ax=axes[1])
    axes[1].set_title("nr_bi_cmap")

    axes[2].imshow(left, cmap="nr_red_transparent")
    axes[2].imshow(right, cmap="nr_blue_transparent")
    axes[2].set_title("Transparent overlay")

    for ax in axes:
        ax.set(xticks=[], yticks=[])
    return fig


def palette(_: np.random.Generator) -> Figure:
    fig, axes = plt.subplots(ncols=2, figsize=(13, 5.5))

    for row, (name, code) in enumerate(NAMED_COLORS.items()):
        axes[0].barh(row, 1, height=0.75, color=name)
        axes[0].text(1.05, row, f"{name}  {code}", va="center", size=13)
    axes[0].set(title="Named colors", xlim=(0, 2.4))

    cmaps = {k: v for k, v in vars(presets).items() if isinstance(v, Colormap)}
    for row, (name, cmap) in enumerate(cmaps.items()):
        gradient = np.linspace(0, 1, 256).reshape(1, -1)
        extent = (0, 1, row - 0.38, row + 0.38)
        axes[1].imshow(gradient, cmap=cmap, extent=extent, aspect="auto")
        axes[1].text(1.05, row, name, va="center", size=13)
    axes[1].set(title="Colormaps", xlim=(0, 2.2), ylim=(len(cmaps) - 0.4, -0.6))

    axes[0].invert_yaxis()
    for ax in axes:
        ax.axis("off")
    return fig


def typography(_: np.random.Generator) -> Figure:
    fig, ax = plt.subplots(figsize=(10, 6))
    sample = "Δ pressure 12.5 ± 0.3 µm, α β γ σ"

    for row, name in enumerate(WEIGHTS):
        weight = (row + 1) * 100
        _write_sample(ax, row, f"{name} ({weight})", weight, sample)
    ax.set(title="Diagramm weights", xlim=(0, 1), ylim=(len(WEIGHTS) - 0.4, -0.6))
    ax.axis("off")
    return fig


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    figures = (
        pressure_traces,
        group_bars,
        cell_clusters,
        auc_ranking,
        distributions,
        heatmaps,
        palette,
        typography,
    )

    for draw in figures:
        with plt.rc_context({"figure.constrained_layout.use": True}):
            fig = draw(np.random.default_rng(SEED))
        if draw not in (palette, typography):
            fig.supxlabel("Synthetic data", size=10, color="grey", x=0.99, ha="right")
        fig.savefig(OUTPUT_DIR / f"{draw.__name__}.png", dpi=150)
        plt.close(fig)


# ──────────────────────────────────────────────────────
# 1.1 Subsection: Helper Functions
# ──────────────────────────────────────────────────────
def _smooth_noise(rng: np.random.Generator, shape: tuple[int, int]) -> np.ndarray:
    kernel = np.ones(9) / 9
    noise = rng.normal(0, 2.5, size=shape)
    return np.array([np.convolve(row, kernel, mode="same") for row in noise])


def _write_sample(ax: Axes, row: int, label: str, weight: int, sample: str) -> None:
    ax.text(0, row, label, weight=weight, size=15, va="center")
    ax.text(0.27, row, sample, weight=weight, size=15, va="center")
    ax.text(0.78, row, "italic", weight=weight, size=15, va="center", style="italic")


# ================================================================
# 2. Section: Main
# ================================================================
if __name__ == "__main__":
    main()
