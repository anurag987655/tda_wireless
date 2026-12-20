import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[4]

CLOUD_DIR = (
    PROJECT_ROOT
    / "experiments"
    / "real_iq"
    / "delay_embedding"
    / "results"
    / "point_clouds"
)

FIGURE_DIR = (
    PROJECT_ROOT
    / "experiments"
    / "real_iq"
    / "delay_embedding"
    / "results"
    / "figures"
)

FIGURE_DIR.mkdir(parents=True, exist_ok=True)

CONDITIONS = ["Nojamming", "Sine", "Gaussian"]

PROJECTIONS = [
    (0, 1, "I[n]", "Q[n]"),
    (0, 2, "I[n]", "I[n+5]"),
    (1, 3, "Q[n]", "Q[n+5]")
]

for condition in CONDITIONS:

    data = np.load(CLOUD_DIR / f"{condition}_tau5.npz")
    cloud = data["point_cloud"]

    fig, axes = plt.subplots(1, 3, figsize=(15, 4))

    for ax, (x, y, xlabel, ylabel) in zip(axes, PROJECTIONS):

        ax.scatter(
            cloud[:, x],
            cloud[:, y],
            s=2,
            alpha=0.3
        )

        ax.set_xlabel(xlabel)
        ax.set_ylabel(ylabel)
        ax.set_title(f"{xlabel} vs {ylabel}")
        ax.grid(alpha=0.2)

    fig.suptitle(f"{condition}: Delay Embedding (tau=5)")
    fig.tight_layout()

    output = FIGURE_DIR / f"{condition}_embedding.png"

    fig.savefig(output, dpi=300)
    plt.close(fig)

    print(f"Saved: {output}")
