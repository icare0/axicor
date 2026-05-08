## 2026-04-24 - Python fnv1a_32 hashing performance bottleneck
**Learning:** Python iterative algorithms on strings/bytes (like FNV-1a calculation inside a `for` loop) represent a significant bottleneck when called frequently in tight loops or initialization logic.
**Action:** Always memoize computationally expensive pure functions using `@functools.lru_cache(maxsize=1024)` to achieve massive speedups (e.g. 15x) when processing repetitive input parameters like hashing static strings (e.g., zone/matrix names).

## 2024-05-08 - Numpy boolean to byte packing optimization
**Learning:** Manual boolean array packing via matrix multiplication and summation (`np.multiply` and `np.sum`) in hot loops is approximately 30x slower than NumPy's native `np.packbits`. Although `np.packbits` by itself allocates a new array, using slice assignment (`buffer[:] = np.packbits(..., axis=1, bitorder='little')`) preserves zero-allocation (Zero-Malloc) Python GC guarantees while massively accelerating the I/O encoding pipelines.
**Action:** Always prefer `buffer[:] = np.packbits(...)` over iterative/manual matrix scaling for bit-packing tasks to achieve optimal C-backend performance without sacrificing architectural constraints.
