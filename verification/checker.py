import numpy as np

def evm(ref, dut):
    return np.sqrt(np.mean(np.abs(ref - dut)**2))
