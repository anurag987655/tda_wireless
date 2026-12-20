import h5py
import numpy as np
from pathlib import Path


# --------------------------------------------------
# Project paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[4]

DATA_FILE = PROJECT_ROOT / "dataset" / "w27.mat"

OUTPUT_DIR = (
    PROJECT_ROOT
    / "experiments"
    / "real_iq"
    / "delay_embedding"
    / "results"
    / "point_clouds"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# Experiment settings
# --------------------------------------------------

CONDITIONS = ["Nojamming", "Sine", "Gaussian"]

OFFSET = 20_000_000
WINDOW_SIZE = 10_000
TAU = 5


# --------------------------------------------------
# Load I/Q signal
# --------------------------------------------------

def load_signal(condition):

    with h5py.File(DATA_FILE, "r") as f:

        data = f[condition]

        I = data[0, OFFSET:OFFSET + WINDOW_SIZE]
        Q = data[1, OFFSET:OFFSET + WINDOW_SIZE]

    if len(I) != WINDOW_SIZE or len(Q) != WINDOW_SIZE:
        raise ValueError(f"Incomplete data window: {condition}")

    # Construct complex-valued signal
    z = I + 1j * Q

    return z


# --------------------------------------------------
# Construct delay-coordinate embedding
# --------------------------------------------------

def delay_embedding(z, tau):

    I = z.real
    Q = z.imag

    # Construct four-dimensional delay vectors
    point_cloud = np.column_stack((
        I[:-tau],
        Q[:-tau],
        I[tau:],
        Q[tau:]
    ))

    return point_cloud


# --------------------------------------------------
# Main experiment
# --------------------------------------------------

def main():

    for condition in CONDITIONS:

        print(f"\nProcessing: {condition}")

        # Load complex signal
        signal = load_signal(condition)

        # Construct R^4 point cloud
        cloud = delay_embedding(signal, TAU)

        # Save point cloud and experiment parameters
        output_file = OUTPUT_DIR / f"{condition}_tau{TAU}.npz"

        np.savez_compressed(
            output_file,
            point_cloud=cloud,
            tau=TAU,
            offset=OFFSET,
            window_size=WINDOW_SIZE,
            condition=condition
        )

        print(f"Original signal shape: {signal.shape}")
        print(f"Embedded point cloud shape: {cloud.shape}")
        print(f"Saved: {output_file}")

        print("\nFirst five embedded points:")
        print(cloud[:5])


if __name__ == "__main__":
    main()
