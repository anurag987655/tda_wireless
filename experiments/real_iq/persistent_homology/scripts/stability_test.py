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

N_POINTS = 500

# Load all point clouds
clouds = {}

for condition in CONDITIONS:
    data = np.load(INPUT_DIR / f"{condition}_tau5.npz")
    clouds[condition] = data["point_cloud"]

    print(condition, clouds[condition].shape)

# Calculate one common transformation
all_points = np.vstack([
    clouds[condition] for condition in CONDITIONS
])

common_mean = all_points.mean(axis=0)
common_std = all_points.std(axis=0)

standardized_clouds = {
    condition: (clouds[condition] - common_mean) / common_std
    for condition in CONDITIONS
}

results = []

for condition in CONDITIONS:

    raw_cloud = clouds[condition]
    std_cloud = standardized_clouds[condition]

    for seed in SEEDS:

        rng = np.random.default_rng(seed)

        indices = rng.choice(
            len(raw_cloud),
            size=N_POINTS,
            replace=False
        )

        raw_sample = raw_cloud[indices]
        std_sample = std_cloud[indices]

        for scaling, points in [
            ("raw", raw_sample),
            ("standardized", std_sample)
        ]:

            start = time.time()

            diagrams = ripser(
                points,
                maxdim=1
            )["dgms"]

            H1 = diagrams[1]

            H1 = H1[np.isfinite(H1[:, 1])]

            persistence = H1[:, 1] - H1[:, 0]

            elapsed = time.time() - start

            results.append({
                "condition": condition,
                "seed": seed,
                "scaling": scaling,
                "H1_count": len(H1),
                "median": np.median(persistence),
                "p90": np.percentile(persistence, 90),
                "p95": np.percentile(persistence, 95),
                "maximum": np.max(persistence),
                "time_seconds": elapsed
            })

            print(
                f"{condition:10s} | "
                f"{seed} | "
                f"{scaling:12s} | "
                f"H1: {len(H1):3d} | "
                f"Max: {np.max(persistence):.4f}"
            )

# Save results
df = pd.DataFrame(results)

output_file = OUTPUT_DIR / "stability_results.csv"

df.to_csv(output_file, index=False)

print("\nResults saved to:", output_file)
print("\nStability experiment completed.")
