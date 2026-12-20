import h5py
import numpy as np

filename = "w27.mat"
window_size = 10000

with h5py.File(filename, "r") as f:

    for name in ["Nojamming", "Sine", "Gaussian"]:

        data = f[name]
        print(f"\n========== {name} ==========")

        # Examine three windows from different locations
        offsets = [0, 1_000_000, 10_000_000]

        for offset in offsets:

            I = data[0, offset:offset + window_size]
            Q = data[1, offset:offset + window_size]

            z = I + 1j * Q

            power = np.mean(np.abs(z)**2)
            amplitude = np.abs(z)

            print(f"\nOffset: {offset}")
            print(f"Mean power: {power:.5f}")
            print(f"Mean amplitude: {np.mean(amplitude):.5f}")
            print(f"Amplitude std: {np.std(amplitude):.5f}")
            print(f"Maximum amplitude: {np.max(amplitude):.5f}")

