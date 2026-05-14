## 2026-04-24 - Python fnv1a_32 hashing performance bottleneck
**Learning:** Python iterative algorithms on strings/bytes (like FNV-1a calculation inside a `for` loop) represent a significant bottleneck when called frequently in tight loops or initialization logic.
**Action:** Always memoize computationally expensive pure functions using `@functools.lru_cache(maxsize=1024)` to achieve massive speedups (e.g. 15x) when processing repetitive input parameters like hashing static strings (e.g., zone/matrix names).

## 2024-05-18 - [Optimizing bit packing in NumPy while maintaining Zero-Malloc constraints]
**Learning:** Native `np.packbits` can be ~40x faster than manually packing bits using `np.multiply` and `np.sum` with power arrays. To use it in hot loops without violating the system's strict zero-allocation architecture, the result of `np.packbits` must be assigned directly to an existing pre-allocated slice using `[:]` (e.g. `buffer[:] = np.packbits(..., axis=1, bitorder='little')`).
**Action:** When bit manipulation is required, always favor NumPy's native C implementations but enforce in-place updates using slice assignment to prevent garbage collection overhead during rapid tick loops.
