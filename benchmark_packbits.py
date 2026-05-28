import numpy as np
import time

B = 1000
bytes_per_tick = 1024

_bool_buffer = np.random.randint(0, 2, size=(B, bytes_per_tick * 8), dtype=np.bool_)
_bits_view = _bool_buffer.view(np.uint8).reshape(B, bytes_per_tick, 8)
_powers = np.array([1, 2, 4, 8, 16, 32, 64, 128], dtype=np.uint8)

_mul_temp = np.zeros((B, bytes_per_tick, 8), dtype=np.uint8)
_packed_buffer = np.zeros((B, bytes_per_tick), dtype=np.uint8)

def orig():
    np.multiply(_bits_view, _powers, out=_mul_temp)
    np.sum(_mul_temp, axis=2, out=_packed_buffer)

def dot():
    np.dot(_bits_view, _powers, out=_packed_buffer)

t0 = time.time()
for _ in range(1000):
    orig()
print("Orig:", time.time() - t0)

t0 = time.time()
for _ in range(1000):
    dot()
print("Dot:", time.time() - t0)
