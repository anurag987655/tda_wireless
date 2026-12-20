import h5py
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path
from npeet import entropy_estimators as ee
from scipy.signal import find_peaks


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[3]

DATA_FILE = PROJECT_ROOT / "dataset" / "w27.mat"

RESULTS_DIR = PROJECT_ROOT / "experiments" / "real_iq" / "results"

FIGURES_DIR = RESULTS_DIR / "figures"
TABLES_DIR = RESULTS_DIR / "tables"

FIGURES_DIR.mkdir(parents=True, exist_ok=True)
TABLES_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# 2. EXPERIMENT SETTINGS
# --------------------------------------------------

# Each key corresponds to a dataset inside w27.mat
CONDITIONS = [
    "Nojamming",
    "Sine",
    "Gaussian",
]

WINDOW_SIZE = 10_000

OFFSETS = [
    10_000_000,
    20_000_000,
    30_000_000,
    40_000_000,
]

MAX_LAG = 100

K_VALUES = [3, 5, 10]

MAX_LAG = 100
K_VALUES = [3, 5, 10]


# --------------------------------------------------
# 3. FUNCTION TO LOAD A SIGNAL WINDOW
# --------------------------------------------------

def load_signal(condition, offset):

    with h5py.File(DATA_FILE, "r") as f:

        data = f[condition]

        I = data[0, offset:offset + WINDOW_SIZE]
        Q = data[1, offset:offset + WINDOW_SIZE]

    if len(I) != WINDOW_SIZE or len(Q) != WINDOW_SIZE:
        raise ValueError(
            f"Incomplete window: {condition}, offset={offset}"
        )

    signal = np.column_stack((I, Q))

    return signal


# --------------------------------------------------
# 4. FUNCTION TO CALCULATE AMI
# --------------------------------------------------

def calculate_ami(signal, condition, offset, k):

    lags = np.arange(1, MAX_LAG + 1)

    ami_values = []

    print(
        f"\nCondition: {condition} | "
        f"Offset: {offset} | k: {k}"
    )

    for lag in lags:

        X = signal[:-lag]
        Y = signal[lag:]

        mi = ee.mi(
            X.tolist(),
            Y.tolist(),
            k=k
        )

        ami_values.append(mi)

        print(f"Lag {lag:3d} | AMI: {mi:.5f}")

    return lags, np.array(ami_values)


# --------------------------------------------------
# 5. FUNCTION TO FIND FIRST LOCAL MINIMUM
# --------------------------------------------------

def find_first_minimum(lags, ami_values):

    minima, _ = find_peaks(-ami_values)

    if len(minima) == 0:
        return None, None

    first_index = minima[0]

    return (
        int(lags[first_index]),
        float(ami_values[first_index])
    )


# --------------------------------------------------
# 6. RUN ALL EXPERIMENT COMBINATIONS
# --------------------------------------------------

all_results = []
summary_results = []

for condition in CONDITIONS:

    for offset in OFFSETS:

        # Load each window only once.
        signal = load_signal(condition, offset)

        for k in K_VALUES:

            lags, ami_values = calculate_ami(
                signal,
                condition,
                offset,
                k
            )

            first_lag, first_ami = find_first_minimum(
                lags,
                ami_values
            )

            # Save every lag's AMI.
            for lag, ami in zip(lags, ami_values):

                all_results.append({
                    "condition": condition,
                    "offset": offset,
                    "window_size": WINDOW_SIZE,
                    "k": k,
                    "lag": int(lag),
                    "ami": float(ami)
                })

            # Save first local minimum.
            summary_results.append({
                "condition": condition,
                "offset": offset,
                "window_size": WINDOW_SIZE,
                "k": k,
                "first_minimum_lag": first_lag,
                "first_minimum_ami": first_ami
            })

            print(
                f"\nFirst minimum: "
                f"lag={first_lag}, AMI={first_ami}"
            )


# --------------------------------------------------
# 7. SAVE RESULTS
# --------------------------------------------------

all_results_df = pd.DataFrame(all_results)
summary_df = pd.DataFrame(summary_results)

all_results_df.to_csv(
    TABLES_DIR / "ami_all_lags.csv",
    index=False
)

summary_df.to_csv(
    TABLES_DIR / "ami_summary.csv",
    index=False
)


# --------------------------------------------------
# 8. PLOT RESULTS
# --------------------------------------------------

for k in K_VALUES:

    plt.figure(figsize=(11, 6))

    for condition in CONDITIONS:

        condition_data = all_results_df[
            (all_results_df["condition"] == condition) &
            (all_results_df["k"] == k)
        ]

        # Average AMI across the four offsets.
        mean_curve = (
            condition_data
            .groupby("lag")["ami"]
            .mean()
        )

        plt.plot(
            mean_curve.index,
            mean_curve.values,
            label=condition
        )

    plt.xlabel("Time delay (samples)")
    plt.ylabel("Mutual information (nats)")

    plt.title(f"Average Mutual Information (k={k})")

    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        FIGURES_DIR / f"ami_comparison_k{k}.png",
        dpi=300
    )

    plt.close()


# --------------------------------------------------
# 9. PRINT SUMMARY
# --------------------------------------------------

print("\n========== AMI SUMMARY ==========")

print(summary_df.to_string(index=False))

print("\nResults saved in:")
print(TABLES_DIR)

print("\nFigures saved in:")
print(FIGURES_DIR)