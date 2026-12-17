"""Render the architecture schematic and E2 out-of-fold summary."""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

ROOT = Path(__file__).resolve().parent
INK = "#172D41"
BLUE = "#215D94"
TEAL = "#137B76"
GREY = "#627587"
LIGHT = "#EAF2FA"
PALE_TEAL = "#E6F3F0"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "font.size": 7,
    "text.color": INK,
    "axes.labelcolor": INK,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.linewidth": 0.65,
    "xtick.color": GREY,
    "ytick.color": GREY,
    "svg.fonttype": "none",
    "pdf.fonttype": 42,
})


def save(fig, name):
    for extension in ("png", "svg", "pdf"):
        fig.savefig(ROOT / f"{name}.{extension}", dpi=450, facecolor="white")
    plt.close(fig)


def box(ax, x, y, width, height, title, detail, fill=LIGHT, edge=BLUE):
    patch = FancyBboxPatch(
        (x, y), width, height, boxstyle="round,pad=0.04,rounding_size=0.13",
        facecolor=fill, edgecolor=edge, linewidth=0.65, zorder=2,
    )
    ax.add_patch(patch)
    ax.text(x + width / 2, y + height * 0.67, title,
            ha="center", va="center", weight="bold", fontsize=7.2, zorder=3)
    ax.text(x + width / 2, y + height * 0.31, detail,
            ha="center", va="center", fontsize=6.4, color=INK, zorder=3)


def arrow(ax, start, end, color=BLUE):
    ax.add_patch(FancyArrowPatch(
        start, end, arrowstyle="-|>", mutation_scale=8, color=color,
        linewidth=0.85, shrinkA=1.5, shrinkB=2.0, zorder=1,
    ))


def method():
    fig, ax = plt.subplots(figsize=(183 / 25.4, 114 / 25.4))
    fig.subplots_adjust(left=0.04, right=0.96, bottom=0.05, top=0.95)
    ax.set(xlim=(-0.13, 18.13), ylim=(0, 10))
    ax.axis("off")
    ax.text(0, 9.86, "CryoAttn-CVAE", fontsize=15, weight="bold", va="top")
    ax.text(0, 9.13, "Temperature-conditioned prediction and inverse design for cryogenic alloys",
            fontsize=8, color=GREY, va="top")
    ax.text(0, 8.14, "a   Forward prediction", fontsize=9, weight="bold")
    box(ax, 0, 6.15, 3.3, 1.35, "Composition encoder", "Element set + fractions")
    box(ax, 0, 4.55, 3.3, 1.35, "Process encoder", "Ordered steps + parameters")
    box(ax, 4.1, 5.35, 3.15, 1.35, "Material encoder", "Cross-attention + pooling")
    box(ax, 8.0, 5.35, 2.95, 1.35, "Material state", "Tokens + latent z")
    box(ax, 11.7, 5.35, 2.9, 1.35, "Conditioned readout", "Attention over state")
    box(ax, 15.35, 5.35, 2.65, 1.35, "YS · UTS · EL", "Mean + log-variance")
    box(ax, 11.7, 7.12, 2.9, 1.08, "Condition query", "Temperature + test context",
        PALE_TEAL, TEAL)
    arrow(ax, (3.3, 6.82), (4.1, 6.20))
    arrow(ax, (3.3, 5.23), (4.1, 5.86))
    arrow(ax, (7.25, 6.02), (8.0, 6.02))
    arrow(ax, (10.95, 6.02), (11.7, 6.02))
    arrow(ax, (14.6, 6.02), (15.35, 6.02))
    arrow(ax, (13.15, 7.12), (13.15, 6.70), TEAL)
    ax.text(8.0, 5.0, "Temperature-free", fontsize=6.6, color=GREY)
    ax.hlines(4.07, 0, 18, color="#CDD8E1", lw=0.7)
    ax.text(0, 3.53, "b   Conditional generation and candidate screening",
            fontsize=9, weight="bold")
    for x, width, title, detail in (
        (0, 3.3, "Design targets", "Temperature + properties"),
        (4.1, 3.15, "Conditional prior", "Seeds latent search"),
        (8.0, 2.95, "Decode candidates", "Composition + process route"),
        (11.7, 2.9, "Re-encode and score", "Ensemble + constraints"),
        (15.35, 2.65, "Pareto candidates", "After screening"),
    ):
        box(ax, x, 1.62, width, 1.35, title, detail, PALE_TEAL, TEAL)
    for left, right in ((3.3, 4.1), (7.25, 8), (10.95, 11.7), (14.6, 15.35)):
        arrow(ax, (left, 2.3), (right, 2.3), TEAL)
    ax.text(0, 0.48, "E2 evaluates the forward predictor (a). Panel b shows the inverse-design workflow.",
            fontsize=7, color=GREY)
    save(fig, "fig01_architecture")


def results():
    with (ROOT / "e2_summary.csv").open(encoding="utf-8", newline="") as source:
        rows = {(r["subset"], r["property"]): r for r in csv.DictReader(source)}
    fig, axes = plt.subplots(2, 3, figsize=(183 / 25.4, 115 / 25.4))
    fig.subplots_adjust(left=0.145, right=0.98, bottom=0.19, top=0.78,
                        wspace=0.33, hspace=0.65)
    fig.text(0.055, 0.95, "E2 | Generalization to held-out compositions",
             fontsize=12, weight="bold", va="top")
    fig.text(0.055, 0.87, "Five-fold composition-grouped cross-validation · five seeds · tensile records",
             fontsize=7.5, color=GREY, va="top")
    subsets = ("All", "77 K", "≤20 K")
    colors = (GREY, BLUE, TEAL)
    markers = ("s", "o", "D")
    for column, prop in enumerate(("YS", "UTS", "EL")):
        units = "MPa" if prop != "EL" else "percentage points"
        axes[0, column].set_title(prop, weight="bold", fontsize=8.5, pad=5)
        for row_index, (metric, xlabel) in enumerate((("r2", "R²"), ("mae", f"MAE ({units})"))):
            ax = axes[row_index, column]
            ax.set_axisbelow(True)
            ax.grid(axis="x", color="#E4EBF1", linewidth=0.6)
            ax.spines["left"].set_visible(False)
            ax.set_ylim(2.55, -0.55)
            ax.set_yticks(range(3), subsets if column == 0 else [""] * 3)
            ax.tick_params(axis="y", length=0, pad=5)
            ax.tick_params(axis="x", length=2.5)
            ax.set_xlabel(xlabel, labelpad=2)
            if metric == "r2":
                ax.set_xlim(0, 0.86)
                ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8])
            elif prop == "EL":
                ax.set_xlim(0, 20)
                ax.set_xticks([0, 5, 10, 15, 20])
            else:
                ax.set_xlim(0, 360)
                ax.set_xticks([0, 100, 200, 300])
            for i, subset in enumerate(subsets):
                data = rows[subset, prop]
                value = float(data[metric])
                spread = float(data[f"{metric}_sd"])
                ax.errorbar(value, i, xerr=spread, fmt=markers[i], color=colors[i],
                            markersize=3.1, elinewidth=1.0, capsize=2, zorder=3)
                if metric == "r2":
                    ax.annotate(f"n={data['n']}", (0.985, i),
                                xycoords=ax.get_yaxis_transform(), xytext=(0, 5),
                                textcoords="offset points", ha="right", va="bottom",
                                color=GREY, fontsize=6.2)
    fig.text(0.055, 0.09, "Markers: mean across seeds. Whiskers: ±1 SD across seeds.",
             fontsize=7, color=GREY)
    fig.text(0.055, 0.045, "n is the number of observed labels per seed. The ≤20 K subset includes exactly 20 K.",
             fontsize=7, color=GREY)
    save(fig, "fig02_e2_validation")


if __name__ == "__main__":
    method()
    results()
