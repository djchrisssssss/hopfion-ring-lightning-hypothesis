"""Regenerate language-neutral manuscript figures from SI scenarios and synthetic images."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from benchmarks import CONDUCTIVITY, diffusion_time, scales
from optics import Projection

OUT = Path(__file__).resolve().parents[1] / "assets"
DARK, BLUE, RED = "#163049", "#137672", "#b24322"
plt.rcParams.update({"font.size": 12, "text.color": DARK, "axes.labelcolor": DARK,
                     "xtick.color": DARK, "ytick.color": DARK, "axes.spines.top": False,
                     "axes.spines.left": False, "axes.spines.right": False})


def timescales():
    fig, ax = plt.subplots(figsize=(9, 4.1), layout="constrained")
    rows = [(r"$\tau_\eta$   4,200 K", diffusion_time(7.2), "90.5 ns", BLUE),
            (r"$\tau_\eta$   20,000 K", diffusion_time(CONDUCTIVITY[20000]), "126 µs", BLUE),
            (r"$\tau_A$   4,200 K, 100 mT", scales(.1)[1], "325 µs", RED),
            (r"$\tau_A$   4,200 K, 10 mT", scales(.01)[1], "3.25 ms", RED),
            (r"$t_{\mathrm{vis}}$   (ref.)", 5., "5 s", DARK)]
    ax.set_xscale("log")
    ax.set_xlim(1e-8, 65)
    ax.set_xticks([1e-8, 1e-6, 1e-4, 1e-2, 1], ["10 ns", "1 µs", "100 µs", "10 ms", "1 s"])
    ax.grid(axis="x", color="#d5e0e4")
    ax.tick_params(axis="y", length=0, pad=9)
    ax.set_yticks(range(len(rows)), [v[0] for v in rows])
    ax.set_ylim(len(rows)-.35, -.7)
    for i, (_, x, label, col) in enumerate(rows):
        ax.hlines(i, 1e-8, x, lw=3, color=col)
        ax.plot(x, i, "o", color=col, ms=9)
        ax.annotate(label, (x, i), (10, 0), textcoords="offset points",
                    color=col, va="center", weight="bold")
    ax.set_xlabel("t    (L = 0.10 m)", labelpad=9)
    fig.savefig(OUT / "timescales.png", dpi=200)
    plt.close(fig)


def projection():
    fig, axes = plt.subplots(3, 3, figsize=(7, 6.9), layout="constrained")
    for row, r in enumerate((.5, 1., 2.)):
        model = Projection(r)
        for col, inc in enumerate((0, 45, 90)):
            ax = axes[row, col]
            c = np.cos(np.radians(inc))
            img = model.image(c).T
            ax.imshow(img, origin="lower", cmap="inferno", vmin=0, vmax=1)
            ax.contour(img, levels=[.5], colors="white", linewidths=1)
            ax.set(xticks=[], yticks=[])
            if row == 0:
                ax.set_title(f"i = {inc}°", weight="bold")
            if col == 0:
                ax.set_ylabel(f"R/a = {r:g}", weight="bold")
            ax.text(.5, .04, f"q = {model.measure(c)[0]:.3f}", transform=ax.transAxes,
                    color="white", ha="center", fontsize=11)
    fig.savefig(OUT / "projection.png", dpi=210)
    plt.close(fig)


if __name__ == "__main__":
    timescales()
    projection()
