import numpy as np
from verification.golden_model import golden_tx_rx
from verification.dut_model import dut_tx_rx

def evm(ref, dut):
    return np.linalg.norm(ref - dut) / np.linalg.norm(ref)

# Test vector
symbols = np.random.randn(64) + 1j * np.random.randn(64)

# Golden vs DUT
golden_out = golden_tx_rx(symbols)
dut_out = dut_tx_rx(symbols)

error = evm(golden_out, dut_out)
print("EVM:", error)

# Expectation:
# At this stage, DUT == Golden (no impairments yet)
assert error < 1e-6, "Golden and DUT should match (no impairments)"
