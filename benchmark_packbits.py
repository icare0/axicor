import numpy as np
import time

B = 100
padded_N = 1024
bytes_per_tick = padded_N // 8

_bool_buffer = np.random.choice([True, False], size=(B, padded_N))
_packed_buffer = np.zeros((B, bytes_per_tick), dtype=np.uint8)

_powers = np.array([1, 2, 4, 8, 16, 32, 64, 128], dtype=np.uint8)
_bits_view = _bool_buffer.view(np.uint8).reshape(B, bytes_per_tick, 8)
_mul_temp = np.zeros((B, bytes_per_tick, 8), dtype=np.uint8)

def manual_packbits():
    np.multiply(_bits_view, _powers, out=_mul_temp)
    np.sum(_mul_temp, axis=2, out=_packed_buffer)

def np_packbits():
    _packed_buffer[:] = np.packbits(_bool_buffer, axis=1, bitorder='little')

# warmup
manual_packbits()
np_packbits()

t0 = time.time()
for _ in range(10000):
    manual_packbits()
t1 = time.time()
print(f"manual_packbits: {t1-t0:.4f}s")

t0 = time.time()
for _ in range(10000):
    np_packbits()
t1 = time.time()
print(f"np_packbits: {t1-t0:.4f}s")
