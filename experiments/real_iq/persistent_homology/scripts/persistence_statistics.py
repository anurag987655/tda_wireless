import numpy as np
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[4]

INPUT_DIR = (
    PROJECT_ROOT
    / "experiments/real_iq/persistent_homology/results/diagrams"
)

CONDITIONS = ["Nojamming", "Sine", "Gaussian"]

for condition in CONDITIONS:

    data = np.load(
        INPUT_DIR / f"{condition}_raw_n500_seed42.npz"
    )

    H1 = data["H1"]

    persistence = H1[:, 1] - H1[:, 0]

    print("\n" + "=" * 45)
    print(condition)
    print("=" * 45)

    print("Number of H1 features:", len(persistence))

    print(f"Median:     {np.median(persistence):.5f}")
    print(f"90th pct:   {np.percentile(persistence, 90):.5f}")
    print(f"95th pct:   {np.percentile(persistence, 95):.5f}")
    print(f"Maximum:    {np.max(persistence):.5f}")

    print("\nFeatures exceeding persistence thresholds:")

    for threshold in [0.05, 0.10, 0.20, 0.40]:
        count = np.sum(persistence > threshold)

        print(f"> {threshold:.2f}: {count}")
