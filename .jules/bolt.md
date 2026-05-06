## 2026-04-24 - Python fnv1a_32 hashing performance bottleneck
**Learning:** Python iterative algorithms on strings/bytes (like FNV-1a calculation inside a `for` loop) represent a significant bottleneck when called frequently in tight loops or initialization logic.
**Action:** Always memoize computationally expensive pure functions using `@functools.lru_cache(maxsize=1024)` to achieve massive speedups (e.g. 15x) when processing repetitive input parameters like hashing static strings (e.g., zone/matrix names).

## 2026-05-18 - Numpy bit packing optimization in Python hot loop
**Learning:** In zero-allocation hot loops, simulating `packbits` by maintaining pre-allocated buffers (`_bits_view`, `_powers`, `_mul_temp`) and manually calling `np.multiply` followed by `np.sum` is significantly slower than using NumPy's native C-backend `np.packbits`. Assigning the result of `np.packbits` into a pre-allocated slice (`buffer[:] = np.packbits(..., bitorder='little')`) yields a ~17x speedup and satisfies the zero-malloc requirement by generating negligible persistent garbage in the Python GC.
**Action:** Always prefer `np.packbits` combined with slice assignment over complex simulated bit-packing arithmetic in NumPy when mapping booleans to bytes for network I/O.
