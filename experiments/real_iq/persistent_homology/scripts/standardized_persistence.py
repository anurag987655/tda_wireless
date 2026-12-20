import numpy as np
import time
from pathlib import Path
from ripser import ripser

# --------------------------------------------------
# Paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[4]

INPUT_DIR = (
    PROJECT_ROOT
    / "experiments/real_iq/delay_embedding/results/point_clouds"
)

OUTPUT_DIR = (
    PROJECT_ROOT
    / "experiments/real_iq/persistent_homology/results/diagrams"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# Settings
# --------------------------------------------------

CONDITIONS = ["Nojamming", "Sine", "Gaussian"]

N_POINTS = 500
RANDOM_SEED = 42
MAX_DIM = 1


# --------------------------------------------------
# Load all point clouds
# --------------------------------------------------

clouds = {}

for condition in CONDITIONS:

    data = np.load(INPUT_DIR / f"{condition}_tau5.npz")

    clouds[condition] = data["point_cloud"]

    print(condition, clouds[condition].shape)


# --------------------------------------------------
# Calculate common scaling parameters
# --------------------------------------------------

pooled_points = np.vstack([
    clouds[condition]
    for condition in CONDITIONS
])

mean = np.mean(pooled_points, axis=0)
std = np.std(pooled_points, axis=0)

print("\nCommon coordinate means:", mean)
print("Common coordinate stds:", std)


# --------------------------------------------------
# Standardize and calculate persistence
# --------------------------------------------------

for condition in CONDITIONS:

    print(f"\nProcessing: {condition}")

    points = clouds[condition]

    # Apply the same scaling transformation
    points_standardized = (points - mean) / std

    # Reproducible sampling
    rng = np.random.default_rng(RANDOM_SEED)

    indices = rng.choice(
        len(points_standardized),
        size=N_POINTS,
        replace=False
    )

    sample = points_standardized[indices]

    # Persistent homology
    start_time = time.time()

    result = ripser(
        sample,
        maxdim=MAX_DIM
    )

    elapsed = time.time() - start_time

    H0 = result["dgms"][0]
    H1 = result["dgms"][1]

    H1_finite = H1[np.isfinite(H1[:, 1])]

    persistence = (
        H1_finite[:, 1] - H1_finite[:, 0]
    )

    print(f"Computation time: {elapsed:.2f} seconds")
    print("H0 features:", len(H0))
    print("H1 features:", len(H1))

    print("Median H1 persistence:", np.median(persistence))
    print("95th percentile:", np.percentile(persistence, 95))
    print("Maximum H1 persistence:", np.max(persistence))

    # Save
    output_file = (
        OUTPUT_DIR
        / f"{condition}_standardized_n500_seed42.npz"
    )

    np.savez_compressed(
        output_file,
        H0=H0,
        H1=H1,
        sample_indices=indices,
        condition=condition,
        n_points=N_POINTS,
        random_seed=RANDOM_SEED,
        tau=5,
        metric="euclidean",
        scaling="pooled_standardization",
        scaling_mean=mean,
        scaling_std=std,
        computation_time=elapsed
    )

    print("Saved:", output_file)

print("\nStandardized experiments completed.")
