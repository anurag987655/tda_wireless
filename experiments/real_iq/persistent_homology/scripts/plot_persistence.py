import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from persim import plot_diagrams

PROJECT_ROOT = Path(__file__).resolve().parents[4]

INPUT_DIR = (
    PROJECT_ROOT
    / "experiments/real_iq/persistent_homology/results/diagrams"
)

OUTPUT_DIR = (
    PROJECT_ROOT
    / "experiments/real_iq/persistent_homology/results/figures"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

CONDITIONS = ["Nojamming", "Sine", "Gaussian"]

for condition in CONDITIONS:

    filename = INPUT_DIR / f"{condition}_raw_n500_seed42.npz"

    data = np.load(filename)

    diagrams = [
        data["H0"],
        data["H1"]
    ]

    fig, ax = plt.subplots(figsize=(8, 6))

    plot_diagrams(
        diagrams,
        plot_only=[0, 1],
        ax=ax,
        title=f"{condition}: Persistent Homology (Raw Coordinates)"
    )

    ax.set_xlabel("Birth")
    ax.set_ylabel("Death")

    plt.tight_layout()

    output_file = OUTPUT_DIR / f"{condition}_raw_n500.png"

    plt.savefig(output_file, dpi=300)

    plt.close()

    print("Saved:", output_file)

print("\nAll persistence diagrams generated.")
