import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[4]

INPUT_FILE = (
    PROJECT_ROOT
    / "experiments/real_iq/persistent_homology/results/stability_results.csv"
)

df = pd.read_csv(INPUT_FILE)

metrics = [
    "H1_count",
    "median",
    "p90",
    "p95",
    "maximum"
]

summary = (
    df.groupby(["condition", "scaling"])[metrics]
    .agg(["mean", "std", "min", "max"])
)

print("\nPERSISTENCE STABILITY SUMMARY")
print("=" * 90)
print(summary.round(4).to_string())

# Save summary
output_file = (
    PROJECT_ROOT
    / "experiments/real_iq/persistent_homology/results/stability_summary.csv"
)

summary.to_csv(output_file)

print("\nSaved:", output_file)
