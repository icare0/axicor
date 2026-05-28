import time
import numpy as np
import sys
sys.path.insert(0, "./axicor-client")
from axicor.encoders import PwmEncoder, PopulationEncoder

# Run a dedicated benchmark for the packbits replacement

def bench_packbits():
    B = 256
    bytes_per_tick = 1250 # 10000 / 8

    # The shape is (B, bytes_per_tick, 8)
    _bits_view = np.random.randint(0, 2, size=(B, bytes_per_tick, 8), dtype=np.uint8)
    _powers = np.array([1, 2, 4, 8, 16, 32, 64, 128], dtype=np.uint8)

    _mul_temp = np.zeros((B, bytes_per_tick, 8), dtype=np.uint8)
    _packed_buffer = np.zeros((B, bytes_per_tick), dtype=np.uint8)

    t0 = time.time()
    for _ in range(10000):
        np.multiply(_bits_view, _powers, out=_mul_temp)
        np.sum(_mul_temp, axis=2, out=_packed_buffer)
    print("Orig:", time.time() - t0)

    t0 = time.time()
    for _ in range(10000):
        np.dot(_bits_view, _powers, out=_packed_buffer)
    print("Dot:", time.time() - t0)

bench_packbits()
