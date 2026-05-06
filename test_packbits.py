import timeit
import numpy as np
import math

B = 16
N = 1000
padded_N = math.ceil(N / 64) * 64
bytes_per_tick = padded_N // 8

_bool_buffer = np.random.rand(B, padded_N) > 0.5
_powers = np.array([1, 2, 4, 8, 16, 32, 64, 128], dtype=np.uint8)
_bits_view = _bool_buffer.view(np.uint8).reshape(B, bytes_per_tick, 8)
_mul_temp = np.zeros((B, bytes_per_tick, 8), dtype=np.uint8)
_packed_buffer = np.zeros((B, bytes_per_tick), dtype=np.uint8)

def manual_packbits():
    np.multiply(_bits_view, _powers, out=_mul_temp)
    np.sum(_mul_temp, axis=2, out=_packed_buffer)
    return _packed_buffer

def native_packbits():
    _packed_buffer[:] = np.packbits(_bool_buffer, axis=1, bitorder='little')
    return _packed_buffer

print(np.array_equal(manual_packbits(), native_packbits()))

setup = "from __main__ import manual_packbits, native_packbits"

t_manual = timeit.timeit("manual_packbits()", setup=setup, number=10_000)
t_native = timeit.timeit("native_packbits()", setup=setup, number=10_000)

print(f"Manual: {t_manual:.4f}s")
print(f"Native: {t_native:.4f}s")
print(f"Speedup: {t_manual / t_native:.2f}x")
