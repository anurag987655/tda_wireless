import h5py
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch

filename = "w27.mat"
fs = 1_000_000
offset = 10_000_000
window_size = 10000

fig, axes = plt.subplots(3, 2, figsize=(13, 10))

with h5py.File(filename, "r") as f:

    for row, name in enumerate(["Nojamming", "Sine", "Gaussian"]):

        data = f[name]

        I = data[0, offset:offset + window_size]
        Q = data[1, offset:offset + window_size]

        z = I + 1j * Q
        amplitude = np.abs(z)

        # Time axis in milliseconds
        time_ms = np.arange(window_size) / fs * 1000

        # Amplitude over time
        axes[row, 0].plot(time_ms, amplitude)
        axes[row, 0].set_title(f"{name}: Amplitude")
        axes[row, 0].set_xlabel("Time (ms)")
        axes[row, 0].set_ylabel("Amplitude")

        # Complex baseband power spectral density
        freq, psd = welch(
            z,
            fs=fs,
            nperseg=2048,
            return_onesided=False
        )

        freq = np.fft.fftshift(freq)
        psd = np.fft.fftshift(psd)

        axes[row, 1].plot(freq / 1000, 10 * np.log10(psd + 1e-15))
        axes[row, 1].set_title(f"{name}: Power Spectral Density")
        axes[row, 1].set_xlabel("Frequency (kHz)")
        axes[row, 1].set_ylabel("PSD (dB/Hz)")

plt.tight_layout()
plt.savefig("signal_comparison.png", dpi=150)
plt.show()
