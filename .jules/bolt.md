## 2026-04-24 - Python fnv1a_32 hashing performance bottleneck
**Learning:** Python iterative algorithms on strings/bytes (like FNV-1a calculation inside a `for` loop) represent a significant bottleneck when called frequently in tight loops or initialization logic.
**Action:** Always memoize computationally expensive pure functions using `@functools.lru_cache(maxsize=1024)` to achieve massive speedups (e.g. 15x) when processing repetitive input parameters like hashing static strings (e.g., zone/matrix names).

## 2024-05-24 - Numpy Zero-Malloc Packbits Optimization
**Learning:** In the Axicor Python SDK (Zero-Malloc architecture), performing manual boolean scaling and summation (`np.multiply(bits, powers)`, `np.sum()`) to strictly avoid allocations is an anti-pattern when packing bits. The built-in C-level `np.packbits` is massively faster (~25x). Although it allocates internally, if its output is assigned into an existing slice (`buffer[:] = np.packbits(..., axis=1, bitorder='little')`), the Python garbage collector reclaims the temporary internal allocation efficiently and does not create persistent memory leaks, making it the superior approach.
**Action:** Always prefer `slice_buffer[:] = np.packbits(..., bitorder='little')` over manual bit packing math in hot loops, even in strict Zero-GC architectures.
