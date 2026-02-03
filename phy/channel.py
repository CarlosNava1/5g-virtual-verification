import numpy as np

def awgn(signal, snr_db):
    power = np.mean(np.abs(signal)**2)
    snr_linear = 10 ** (snr_db / 10)
    noise_power = power / snr_linear
    noise = np.sqrt(noise_power / 2) * (
        np.random.randn(*signal.shape) + 1j * np.random.randn(*signal.shape)
    )
    return signal + noise


def rayleigh_fading(signal):
    h = (np.random.randn() + 1j * np.random.randn()) / np.sqrt(2)
    return h * signal


def apply_channel(signal, snr_db=20):
    faded = rayleigh_fading(signal)
    noisy = awgn(faded, snr_db)
    return noisy
