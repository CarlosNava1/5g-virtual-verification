from phy.ofdm import ofdm_tx, ofdm_rx
from phy.channel import apply_channel

def dut_tx_rx(bits):
    tx = ofdm_tx(bits)
    ch = apply_channel(tx, snr_db=20)
    rx = ofdm_rx(ch)
    return rx
