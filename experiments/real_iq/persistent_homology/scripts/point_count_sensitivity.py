import time
import numpy as np
import pandas as pd

from pathlib import Path
from ripser import ripser

PROJECT_ROOT = Path(__file__).resolve().parents[4]

INPUT_DIR = (
    PROJECT_ROOT
    / "experiments/real_iq/delay_embedding/results/point_clouds"
)

OUTPUT_DIR = (
    PROJECT_ROOT
    / "experiments/real_iq/persistent_homology/results"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

CONDITIONS = ["Nojamming", "Sine", "Gaussian"]

SEEDS = [42, 123, 456, 789, 2026]

POINT_COUNTS = [500, 1000, 2000]

MAX_DIM = 1

# Load point clouds
clouds = {}

for condition in CONDITIONS:

    data = np.load(INPUT_DIR / f"{condition}_tau5.npz")

    clouds[condition] = data["point_cloud"]

    print(condition, clouds[condition].shape)


results = []

for condition in CONDITIONS:

    cloud = clouds[condition]

    for seed in SEEDS:

        rng = np.random.default_rng(seed)

        # One random ordering for nested sampling
        indices = rng.permutation(len(cloud))

        for n_points in POINT_COUNTS:

            sample_indices = indices[:n_points]

            points = cloud[sample_indices]

            start = time.time()

            diagrams = ripser(
                points,
                maxdim=MAX_DIM
            )["dgms"]

            H1 = diagrams[1]

            H1 = H1[np.isfinite(H1[:, 1])]

            persistence = H1[:, 1] - H1[:, 0]

            elapsed = time.time() - start

            results.append({
                "condition": condition,
                "seed": seed,
                "n_points": n_points,
                "H1_count": len(H1),
                "median": np.median(persistence),
                "p90": np.percentile(persistence, 90),
                "p95": np.percentile(persistence, 95),
                "maximum": np.max(persistence),
                "time_seconds": elapsed
            })

            print(
                f"{condition:10s} | "
                f"Seed: {seed} | "
                f"Points: {n_points:4d} | "
                f"H1: {len(H1):3d} | "
                f"Median: {np.median(persistence):.5f} | "
                f"Max: {np.max(persistence):.4f} | "
                f"Time: {elapsed:.2f}s"
            )


# Save results
df = pd.DataFrame(results)

output_file = OUTPUT_DIR / "point_count_sensitivity.csv"

df.to_csv(output_file, index=False)

print("\nResults saved to:", output_file)

print("\nExperiment completed.")
