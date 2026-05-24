## 2026-04-24 - Python fnv1a_32 hashing performance bottleneck
**Learning:** Python iterative algorithms on strings/bytes (like FNV-1a calculation inside a `for` loop) represent a significant bottleneck when called frequently in tight loops or initialization logic.
**Action:** Always memoize computationally expensive pure functions using `@functools.lru_cache(maxsize=1024)` to achieve massive speedups (e.g. 15x) when processing repetitive input parameters like hashing static strings (e.g., zone/matrix names).

## 2026-04-24 - Zero-Allocation `np.packbits` Performance Gain
**Learning:** Manual boolean scaling (`np.multiply` / `np.sum`) in Numpy, while avoiding heap allocations, is significantly slower than using the C-optimized `np.packbits`. Although `np.packbits` lacks an `out=` parameter, assigning its result directly to a buffer slice (`buffer[:] = np.packbits(...)`) generates effectively zero persistent garbage, bypassing allocation penalties and substantially improving performance.
**Action:** Always prefer `buffer[:] = np.packbits(...)` over manual boolean arithmetic for Zero-Malloc I/O pipelines.
