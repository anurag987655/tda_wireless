import numpy as np
import time
from pathlib import Path
from ripser import ripser

# --------------------------------------------------
# 1. Project paths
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
# 2. Experiment settings
# --------------------------------------------------

CONDITIONS = ["Nojamming", "Sine", "Gaussian"]

N_POINTS = 500
RANDOM_SEED = 42
MAX_DIM = 1


# --------------------------------------------------
# 3. Process each condition
# --------------------------------------------------

for condition in CONDITIONS:

    print(f"\nProcessing: {condition}")

    # Load point cloud
    input_file = INPUT_DIR / f"{condition}_tau5.npz"

    data = np.load(input_file)

    point_cloud = data["point_cloud"]

    print("Original point cloud:", point_cloud.shape)

    # Randomly select 500 points
    rng = np.random.default_rng(RANDOM_SEED)

    indices = rng.choice(
        len(point_cloud),
        size=N_POINTS,
        replace=False
    )

    points = point_cloud[indices]

    print("Selected points:", points.shape)

    # Calculate persistent homology
    start_time = time.time()

    result = ripser(
        points,
        maxdim=MAX_DIM
    )

    elapsed = time.time() - start_time

    diagrams = result["dgms"]

    H0 = diagrams[0]
    H1 = diagrams[1]

    # --------------------------------------------------
    # 4. Basic persistence statistics
    # --------------------------------------------------

    H0_finite = H0[np.isfinite(H0[:, 1])]

    H1_finite = H1[np.isfinite(H1[:, 1])]

    H1_persistence = H1_finite[:, 1] - H1_finite[:, 0]

    print(f"Computation time: {elapsed:.2f} seconds")

    print("H0 features:", len(H0))
    print("Finite H0 features:", len(H0_finite))

    print("H1 features:", len(H1))
    print("Finite H1 features:", len(H1_finite))

    if len(H1_persistence) > 0:
        print(
            "Longest H1 persistence:",
            np.max(H1_persistence)
        )

    # --------------------------------------------------
    # 5. Save persistence diagrams and metadata
    # --------------------------------------------------

    output_file = (
        OUTPUT_DIR
        / f"{condition}_raw_n{N_POINTS}_seed{RANDOM_SEED}.npz"
    )

    np.savez_compressed(
        output_file,
        H0=H0,
        H1=H1,
        sample_indices=indices,
        condition=condition,
        n_points=N_POINTS,
        random_seed=RANDOM_SEED,
        tau=int(data["tau"]),
        offset=int(data["offset"]),
        metric="euclidean",
        scaling="raw",
        computation_time=elapsed
    )

    print("Saved:", output_file)

print("\nAll experiments completed.")
