import h5py
import numpy as np

filename = "w27.mat"

with h5py.File(filename, "r") as f:

    for name in ["Nojamming", "Sine", "Gaussian"]:

        print(f"\n========== {name} ==========")

        data = f[name]

        # Read only 10,000 samples
        I = data[0, :10000]
        Q = data[1, :10000]

        z = I + 1j * Q

        print("First 5 I:", I[:5])
        print("First 5 Q:", Q[:5])
        print("First 5 complex samples:", z[:5])

        print("Mean I:", np.mean(I))
        print("Mean Q:", np.mean(Q))
        print("Mean signal power:", np.mean(np.abs(z)**2))
        print("Maximum amplitude:", np.max(np.abs(z)))
