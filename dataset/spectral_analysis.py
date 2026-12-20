import h5py
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch, find_peaks

filename = "w27.mat"

fs = 1_000_000
offset = 10_000_000
window_size = 100_000

fig, axes = plt.subplots(3, 1, figsize=(12, 10))

with h5py.File(filename, "r") as f:

    for ax, name in zip(
        axes, ["Nojamming", "Sine", "Gaussian"]
    ):

        data = f[name]

        I = data[0, offset:offset + window_size]
        Q = data[1, offset:offset + window_size]

        z = I + 1j * Q

        # Remove overall complex DC offset
        z = z - np.mean(z)

        freq, psd = welch(
            z,
            fs=fs,
            nperseg=8192,
            return_onesided=False
        )

        freq = np.fft.fftshift(freq)
        psd = np.fft.fftshift(psd)

        psd_db = 10 * np.log10(psd + 1e-15)

        ax.plot(freq / 1000, psd_db)
        ax.set_title(name)
        ax.set_xlabel("Frequency (kHz)")
        ax.set_ylabel("PSD (dB/Hz)")

        peaks, _ = find_peaks(
            psd_db,
            prominence=5
        )

        strongest = peaks[
            np.argsort(psd_db[peaks])[-10:][::-1]
        ]

        print(f"\n{name}: strongest spectral peaks")

        for p in strongest:
            print(
                f"Frequency: {freq[p]:9.2f} Hz | "
                f"PSD: {psd_db[p]:.2f} dB/Hz"
            )

plt.tight_layout()
plt.savefig("spectral_analysis.png", dpi=150)
plt.show()