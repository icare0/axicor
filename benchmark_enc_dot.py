import time
import numpy as np

import sys
sys.path.insert(0, "./axicor-client")
from axicor.encoders import PwmEncoder, PopulationEncoder

# Monkey patch _manual_packbits
def _manual_packbits_dot(self):
    np.dot(self._bits_view, self._powers, out=self._packed_buffer)

PwmEncoder._manual_packbits = _manual_packbits_dot
PopulationEncoder._manual_packbits = _manual_packbits_dot

def bench_pwm():
    N = 10000
    B = 256
    enc = PwmEncoder(N, B)
    sensors = np.random.rand(N).astype(np.float16)
    tx_view = memoryview(bytearray(enc.total_bytes))

    t0 = time.time()
    for _ in range(1000):
        enc.encode_into(sensors, tx_view)
    print("Pwm:", time.time() - t0)

def bench_pop():
    V = 100
    M = 100
    B = 256
    enc = PopulationEncoder(V, M, B)
    states = np.random.rand(V).astype(np.float16)
    tx_view = memoryview(bytearray(enc.total_bytes))

    t0 = time.time()
    for _ in range(1000):
        enc.encode_into(states, tx_view)
    print("Pop:", time.time() - t0)

bench_pwm()
bench_pop()
