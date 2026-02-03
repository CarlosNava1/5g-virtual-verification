import numpy as np

# ---------- Golden (ideal) ----------
def ofdm_tx(symbols):
    return np.fft.ifft(symbols)

def ofdm_rx(signal):
    return np.fft.fft(signal)

# ---------- DUT (hardware-like) ----------
def ofdm_modulate(symbols, cp_len=0):
    """
    OFDM modulator with cyclic prefix
    """
    time_sig = np.fft.ifft(symbols)

    if cp_len > 0:
        cp = time_sig[-cp_len:]
        time_sig = np.concatenate([cp, time_sig])

    return time_sig

def ofdm_demodulate(signal, cp_len=0):
    """
    OFDM demodulator with cyclic prefix removal
    """
    if cp_len > 0:
        signal = signal[cp_len:]

    return np.fft.fft(signal)
