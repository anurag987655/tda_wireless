import numpy as np
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[4]

INPUT_DIR = (
    PROJECT_ROOT
    / "experiments/real_iq/persistent_homology/results/diagrams"
)

CONDITIONS = ["Nojamming", "Sine", "Gaussian"]
SCALINGS = ["raw", "standardized"]

for condition in CONDITIONS:

    for scaling in SCALINGS:

        filename = (
            INPUT_DIR
            / f"{condition}_{scaling}_n500_seed42.npz"
        )

        data = np.load(filename)

        H1 = data["H1"]

        H1 = H1[np.isfinite(H1[:, 1])]

        persistence = H1[:, 1] - H1[:, 0]

        order = np.argsort(persistence)[::-1]

        print("\n" + "=" * 60)
        print(f"{condition} | {scaling.upper()}")
        print("=" * 60)

        print("H1 count:", len(H1))
        print(f"Median: {np.median(persistence):.5f}")
        print(f"95th percentile: {np.percentile(persistence, 95):.5f}")
        print(f"Maximum: {np.max(persistence):.5f}")

        print("\nTop 5 features:")

        for i in order[:5]:

            birth, death = H1[i]

            print(
                f"Birth: {birth:.5f} | "
                f"Death: {death:.5f} | "
                f"Persistence: {death-birth:.5f}"
            )
