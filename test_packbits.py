import numpy as np
import time

B = 100
bytes_per_tick = 8
N = bytes_per_tick * 8
bool_buffer = np.random.rand(B, N) > 0.5

powers = np.array([1, 2, 4, 8, 16, 32, 64, 128], dtype=np.uint8)
bits_view = bool_buffer.view(np.uint8).reshape(B, bytes_per_tick, 8)
mul_temp = np.zeros((B, bytes_per_tick, 8), dtype=np.uint8)
packed_buffer1 = np.zeros((B, bytes_per_tick), dtype=np.uint8)
packed_buffer2 = np.zeros((B, bytes_per_tick), dtype=np.uint8)

def manual_pack():
    np.multiply(bits_view, powers, out=mul_temp)
    np.sum(mul_temp, axis=2, out=packed_buffer1)

def builtin_pack():
    packed_buffer2[:] = np.packbits(bool_buffer, axis=1, bitorder='little')

# verify identical results
manual_pack()
builtin_pack()
assert np.array_equal(packed_buffer1, packed_buffer2)

# timing
t0 = time.time()
for _ in range(10000):
    manual_pack()
print("Manual:", time.time() - t0)

t0 = time.time()
for _ in range(10000):
    builtin_pack()
print("Builtin:", time.time() - t0)
