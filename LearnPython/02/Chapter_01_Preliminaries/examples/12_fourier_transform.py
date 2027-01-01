"""1.3.1 — Example 12: Fourier transform."""

import numpy as np
signal = np.array([0, 1, 0, -1])
frequency = np.fft.fft(signal)
print(frequency)
