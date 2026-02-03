from phy.ofdm import ofdm_modulate, ofdm_demodulate

def golden_tx_rx(symbols):
    tx = ofdm_modulate(symbols)
    rx = ofdm_demodulate(tx)
    return rx
