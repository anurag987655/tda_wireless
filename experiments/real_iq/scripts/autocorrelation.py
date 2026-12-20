import h5py
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd 
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[3]
DATA_FILE = PROJECT_ROOT / "dataset" / "w27.mat"
DATA_NAMES = ["Nojamming", "Sine", "Gaussian"]

# Experiment settings
WINDOW_SIZE = 100_000
OFFSETS = [10_000_000, 20_000_000, 30_000_000, 40_000_000]
MAX_LAG = 500

def calculate_acf(z, max_lag):
    """
    Calculate normalized magnitude autocorrelation.
    """

    # Remove the mean (DC component)
    z = z - np.mean(z)

    # Store autocorrelation values
    acf_complex = np.zeros(max_lag + 1, dtype=complex)

    # Calculate autocorrelation at each lag
    for lag in range(max_lag + 1):
        acf_complex[lag] = np.mean(
            z[:len(z) - lag] * np.conj(z[lag:])
        )

    # Normalize using the zero-lag autocorrelation
    acf = np.abs(acf_complex)

    if acf[0] == 0:
        raise ValueError("Zero-power signal: ACF cannot be normalized.")

    acf /= acf[0]

    return acf


results = []

with h5py.File(DATA_FILE, "r") as f:

    for data_name in DATA_NAMES:

        print(f"\nProcessing: {data_name}")

        data = f[data_name]

        for offset in OFFSETS:

            # Read one window of I/Q samples
            I = data[0, offset:offset + WINDOW_SIZE]
            Q = data[1, offset:offset + WINDOW_SIZE]

            if len(I) != WINDOW_SIZE or len(Q) != WINDOW_SIZE:
                raise ValueError(f"Incomplete window: {data_name}, offset {offset}")

            # Construct complex signal
            z = I + 1j * Q

            # Calculate autocorrelation
            acf = calculate_acf(z, MAX_LAG)

            # Extract summary measurements
            row = {
                "condition": data_name,
                "offset": offset,
                "mean_acf_1_100": np.mean(acf[1:101]),
                "mean_acf_101_500": np.mean(acf[101:501]),
                "acf_8": acf[8],
                "acf_64": acf[64],
                "acf_128": acf[128]
            }

            results.append(row)

            print(
                f"Offset {offset:>10,} | "
                f"Short: {row['mean_acf_1_100']:.5f} | "
                f"Long: {row['mean_acf_101_500']:.5f}"
            )


df = pd.DataFrame(results)

print("\n========== AUTOCORRELATION SUMMARY ==========")
print(df.to_string(index=False))

# Save numerical results
OUTPUT = PROJECT_ROOT / "experiments/real_iq/results/tables"
OUTPUT.mkdir(parents=True, exist_ok=True)

df.to_csv(
    OUTPUT / "autocorrelation_stability.csv",
    index=False
)