import h5py
import numpy as np
from scipy.signal import welch

filename = "w27.mat"

fs = 1_000_000
offset = 10_000_000
window_size = 100_000

with h5py.File(filename, "r") as f:

    for name in ["Nojamming", "Sine", "Gaussian"]:

        data = f[name]

        I = data[0, offset:offset + window_size]
        Q = data[1, offset:offset + window_size]

        z = I + 1j * Q

        freq, psd = welch(
            z,
            fs=fs,
            nperseg=8192,
            return_onesided=False
        )

        # Exclude DC bin for these initial comparisons
        psd = np.fft.fftshift(psd)
        psd = psd[1:]

        psd = np.maximum(psd, 1e-20)

        # Normalize spectral distribution
        p = psd / np.sum(psd)

        spectral_flatness = (
            np.exp(np.mean(np.log(psd))) /
            np.mean(psd)
        )

        spectral_entropy = (
            -np.sum(p * np.log2(p)) /
            np.log2(len(p))
        )

        peak_to_median = (
            10 * np.log10(np.max(psd) / np.median(psd))
        )

        print(f"\n========== {name} ==========")
        print(f"Spectral flatness: {spectral_flatness:.6f}")
        print(f"Spectral entropy: {spectral_entropy:.6f}")
        print(f"Peak-to-median PSD: {peak_to_median:.3f} dB")