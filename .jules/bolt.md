## 2026-04-24 - Python fnv1a_32 hashing performance bottleneck
**Learning:** Python iterative algorithms on strings/bytes (like FNV-1a calculation inside a `for` loop) represent a significant bottleneck when called frequently in tight loops or initialization logic.
**Action:** Always memoize computationally expensive pure functions using `@functools.lru_cache(maxsize=1024)` to achieve massive speedups (e.g. 15x) when processing repetitive input parameters like hashing static strings (e.g., zone/matrix names).

## 2024-04-24 - Numpy Zero-Malloc packbits optimization
**Learning:** `np.packbits` lacks an `out=` parameter, but assigning to an existing array slice (`buffer[:] = np.packbits(...)`) effectively creates zero persistent garbage in the Python GC. This approach is significantly faster than manual boolean scaling and summation (`np.multiply` + `np.sum`) for packing bits.
**Action:** Always prefer `buffer[:] = np.packbits(..., axis=1, bitorder='little')` over manual bit manipulation when Zero-GC (Zero-Malloc) architectural constraints are required for network encoding pipelines.
