import time
import numpy as np

import sys
sys.path.insert(0, "./axicor-client")
from axicor.encoders import PwmEncoder, PopulationEncoder

def bench_pwm_orig():
    N = 10000
    B = 256
    enc = PwmEncoder(N, B)
    sensors = np.random.rand(N).astype(np.float16)
    tx_view = memoryview(bytearray(enc.total_bytes))

    t0 = time.time()
    for _ in range(100):
        enc.encode_into(sensors, tx_view)
    print("Pwm Orig:", time.time() - t0)

def bench_pwm_dot():
    N = 10000
    B = 256
    enc = PwmEncoder(N, B)

    def _manual_packbits_dot(self):
        np.dot(self._bits_view, self._powers, out=self._packed_buffer)
    PwmEncoder._manual_packbits = _manual_packbits_dot

    sensors = np.random.rand(N).astype(np.float16)
    tx_view = memoryview(bytearray(enc.total_bytes))

    t0 = time.time()
    for _ in range(100):
        enc.encode_into(sensors, tx_view)
    print("Pwm Dot:", time.time() - t0)

bench_pwm_orig()
bench_pwm_dot()
