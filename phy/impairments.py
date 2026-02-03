import numpy as np

def apply_cfo(signal, cfo_hz, fs):
    n = np.arange(len(signal))
    return signal * np.exp(1j * 2 * np.pi * cfo_hz * n / fs)
