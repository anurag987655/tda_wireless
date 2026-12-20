import numpy as np
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[4]

CLOUD_DIR = (
    PROJECT_ROOT
    / "experiments"
    / "real_iq"
    / "delay_embedding"
    / "results"
    / "point_clouds"
)

CONDITIONS = ["Nojamming", "Sine", "Gaussian"]

COORDINATES = [
    "I[n]",
    "Q[n]",
    "I[n+5]",
    "Q[n+5]"
]

for condition in CONDITIONS:

    file = CLOUD_DIR / f"{condition}_tau5.npz"

    data = np.load(file)
    cloud = data["point_cloud"]

    print(f"\n{'='*50}")
    print(condition)
    print(f"{'='*50}")

    print("Shape:", cloud.shape)

    for i, name in enumerate(COORDINATES):

        values = cloud[:, i]

        print(f"\n{name}")
        print(f"Mean:   {np.mean(values):.5f}")
        print(f"Std:    {np.std(values):.5f}")
        print(f"Min:    {np.min(values):.5f}")
        print(f"Max:    {np.max(values):.5f}")
