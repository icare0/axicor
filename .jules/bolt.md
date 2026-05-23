## 2026-04-24 - Python fnv1a_32 hashing performance bottleneck
**Learning:** Python iterative algorithms on strings/bytes (like FNV-1a calculation inside a `for` loop) represent a significant bottleneck when called frequently in tight loops or initialization logic.
**Action:** Always memoize computationally expensive pure functions using `@functools.lru_cache(maxsize=1024)` to achieve massive speedups (e.g. 15x) when processing repetitive input parameters like hashing static strings (e.g., zone/matrix names).
## 2026-05-23 - Zero-Garbage Bit Packing Optimization
**Learning:** Manual bit-packing in Numpy using boolean-to-integer multiplication and summation across axes is severely unoptimized and slow.  is massively faster (e.g., 35x speedup), but natively it allocates memory. However,  can be executed within a zero-GC pipeline by assigning its output directly to a pre-allocated array slice (`buffer[:] = np.packbits(...)`).
**Action:** Always prefer  over manual  /  combinations when packing bits inside hot loops that require strict zero-allocation (Zero-GC) constraints.
## 2026-04-25 - Zero-Garbage Bit Packing Optimization
**Learning:** Manual bit-packing in Numpy using boolean-to-integer multiplication and summation across axes is severely unoptimized and slow. `np.packbits` is massively faster (e.g., 35x speedup), but natively it allocates memory. However, `np.packbits` can be executed within a zero-GC pipeline by assigning its output directly to a pre-allocated array slice (`buffer[:] = np.packbits(...)`).
**Action:** Always prefer `buffer[:] = np.packbits(..., axis=1, bitorder='little')` over manual `np.multiply` / `np.sum` combinations when packing bits inside hot loops that require strict zero-allocation (Zero-GC) constraints.
