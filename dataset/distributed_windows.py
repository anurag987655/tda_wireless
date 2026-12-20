import h5py
import numpy as np

filename = "w27.mat"
window_size = 10000
num_windows = 20

with h5py.File(filename, "r") as f:

    for name in ["Nojamming", "Sine", "Gaussian"]:

        data = f[name]
        total_samples = data.shape[1]

        offsets = np.linspace(
            0,
            total_samples - window_size,
            num_windows,
            dtype=int
        )

        powers = []
        amplitude_stds = []

        print(f"\n========== {name} ==========")

        for offset in offsets:

            I = data[0, offset:offset + window_size]
            Q = data[1, offset:offset + window_size]

            z = I + 1j * Q
            amplitude = np.abs(z)

            power = np.mean(amplitude**2)
            amp_std = np.std(amplitude)

            powers.append(power)
            amplitude_stds.append(amp_std)

            print(
                f"Offset {offset:>10}: "
                f"Power={power:.4f}, "
                f"Amplitude std={amp_std:.4f}"
            )

        print("\nSUMMARY")
        print(f"Median power: {np.median(powers):.4f}")
        print(f"Power IQR: {np.percentile(powers, 75) - np.percentile(powers, 25):.4f}")
        print(f"Median amplitude std: {np.median(amplitude_stds):.4f}")
        print(f"Amplitude std IQR: {np.percentile(amplitude_stds, 75) - np.percentile(amplitude_stds, 25):.4f}")
